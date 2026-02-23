import json
import math
import os
import time
from collections import deque
from pathlib import Path
from typing import Any, Deque, Dict, Optional, Tuple, Union

# ---- Optional UI overlay dependency (Tkinter) ----
try:
    import tkinter as tk
    from tkinter import Label

    TKINTER_AVAILABLE = True
except (ImportError, ModuleNotFoundError):
    TKINTER_AVAILABLE = False
    print("[Warning] tkinter not available. Visual overlays will be disabled.")

# ---- Core runtime dependencies ----
import mlx.core as mx
import pyautogui
import sounddevice as sd
import soundfile as sf
from PIL import Image, ImageChops, ImageDraw, ImageGrab
from pynput.mouse import Controller as MouseController
from rich import print
from rich.prompt import Prompt

# ---- MLX-VLM model utilities ----
from mlx_vlm import load, generate

# ---- Model configuration ----
MODEL_PATH = "mlx-community/Qwen2.5-VL-7B-Instruct-4bit"

# ---- Processor image-token constraints ----
MIN_PIXELS = 256 * 28 * 28
MAX_PIXELS = 1280 * 28 * 28

# ---- Screenshot downscaling for the model ----
MAX_SCREENSHOT_SIDE = 1280

# ---- Loop control and progress heuristics ----
SCREEN_CHANGE_DIFF_RATIO_THRESHOLD = 0.004
REPEAT_ACTION_LIMIT = 3
NO_PROGRESS_LIMIT = 3
POST_ACTION_SETTLE_SECONDS = 0.25
MAX_STEPS = 15

SCRIPT_DIR = Path(__file__).parent.absolute()
mouse = MouseController()


# ---------------------------
# Config helpers
# ---------------------------

def cfg_get(cfg: Any, key: str) -> Any:
    # Dictionary and object config access compatibility
    if isinstance(cfg, dict):
        return cfg.get(key)
    return getattr(cfg, key, None)


# ---------------------------
# Image capture and change detection
# ---------------------------

def to_rgb(img: Image.Image) -> Image.Image:
    # Stable RGB format for downstream operations
    return img.convert("RGB") if img.mode != "RGB" else img


def downscale_image(img: Image.Image, max_side: int = MAX_SCREENSHOT_SIDE) -> Image.Image:
    # Downscale for model input to reduce tokenization and memory pressure
    img = to_rgb(img)
    w, h = img.size
    scale = min(1.0, max_side / float(max(w, h)))
    if scale >= 1.0:
        return img
    new_w = max(1, int(w * scale))
    new_h = max(1, int(h * scale))
    return img.resize((new_w, new_h), Image.BICUBIC)


def capture_screen_for_model(max_side: int = MAX_SCREENSHOT_SIDE) -> Tuple[Image.Image, Image.Image, float, float]:
    # Capture full-resolution screen, plus a scaled copy for the model
    raw = to_rgb(ImageGrab.grab())
    scaled = downscale_image(raw, max_side=max_side)
    raw_w, raw_h = raw.size
    scaled_w, scaled_h = scaled.size
    scale_x = raw_w / float(scaled_w)
    scale_y = raw_h / float(scaled_h)
    return raw, scaled, scale_x, scale_y


def screen_change_ratio(img_a: Image.Image, img_b: Image.Image, size: int = 256) -> float:
    # Compute approximate screen-change ratio on thumbnails
    a = to_rgb(img_a).resize((size, size), Image.BILINEAR)
    b = to_rgb(img_b).resize((size, size), Image.BILINEAR)
    diff = ImageChops.difference(a, b)

    hist = diff.histogram()
    total = 0
    count = size * size * 3

    for value, n in enumerate(hist):
        total += value * n

    return total / float(count * 255.0)


# ---------------------------
# Robust JSON extraction and normalization
# ---------------------------

def find_first_json_object(text: str) -> Optional[Dict[str, Any]]:
    # Extract first valid JSON object from an arbitrary string
    decoder = json.JSONDecoder()
    for i, ch in enumerate(text):
        if ch != "{":
            continue
        try:
            obj, _ = decoder.raw_decode(text[i:])
            if isinstance(obj, dict):
                return obj
        except Exception:
            continue
    return None


def extract_field(prefix: str, text: str) -> Optional[str]:
    # Extract lines formatted as "Prefix: value"
    prefix_l = prefix.lower() + ":"
    for line in text.splitlines():
        s = line.strip()
        if s.lower().startswith(prefix_l):
            return s.split(":", 1)[-1].strip()
    return None


def normalize_action(action: Optional[str]) -> str:
    # Normalize action to upper-case command string
    return (action or "").strip().upper()


def normalize_plan(plan: str) -> str:
    # Normalize common duplicated "Plan: Plan:" formatting
    p = plan.strip()
    while p.lower().startswith("plan:"):
        p = p.split(":", 1)[-1].strip()
    return p


def action_signature(action_data: Dict[str, Any]) -> str:
    # Create stable signature for repeat-action detection
    act = normalize_action(str(action_data.get("action", "")))
    pos = action_data.get("position")
    val = action_data.get("value")

    if isinstance(pos, list) and len(pos) == 2 and all(isinstance(x, (int, float)) for x in pos):
        return f"{act}@{int(round(pos[0]))},{int(round(pos[1]))}|{str(val)[:40]}"

    if (
            isinstance(pos, list)
            and len(pos) == 2
            and all(isinstance(p, list) and len(p) == 2 for p in pos)
            and all(isinstance(x, (int, float)) for p in pos for x in p)
    ):
        p1, p2 = pos
        return (
            f"{act}@{int(round(p1[0]))},{int(round(p1[1]))}"
            f"->{int(round(p2[0]))},{int(round(p2[1]))}|{str(val)[:40]}"
        )

    return f"{act}|{str(val)[:40]}"


# ---------------------------
# Visual overlays and cursor feedback
# ---------------------------

def animate_cursor_movement(start_x, start_y, end_x, end_y, duration=0.2):
    # Smooth cursor motion animation
    steps = 15
    for i in range(steps + 1):
        t = i / steps
        x = start_x + (end_x - start_x) * t
        y = start_y + (end_y - start_y) * t
        mouse.position = (x, y)
        time.sleep(duration / steps)


def highlight_click(x, y, duration=0.1):
    # Small circular cursor motion at click location
    current_pos = mouse.position
    animate_cursor_movement(current_pos[0], current_pos[1], x, y)
    radius = 5
    steps = 8
    for i in range(steps):
        angle = 2 * 3.14159 * i / steps
        mouse.position = (x + radius * math.cos(angle), y + radius * math.sin(angle))
        time.sleep(duration / steps)
    mouse.position = (x, y)


def create_action_overlay(action_type, x, y, color="red", duration=0.8):
    # Transient overlay label near the action point
    if not TKINTER_AVAILABLE:
        return None
    try:
        root = tk.Tk()
        root.overrideredirect(True)
        root.attributes("-topmost", True)
        root.attributes("-alpha", 0.7)
        root.config(bg="black")
        offset_x, offset_y = 20, 20
        root.geometry(f"+{x + offset_x}+{y + offset_y}")
        label = Label(root, text=action_type, fg=color, bg="black", font=("Arial", 12, "bold"))
        label.pack(padx=10, pady=5)
        canvas = tk.Canvas(root, width=40, height=40, bg="black", highlightthickness=0)
        canvas.pack()
        canvas.create_oval(5, 5, 35, 35, outline=color, width=2)
        root.after(int(duration * 1000), root.destroy)
        root.update()
        return root
    except Exception:
        return None


def safe_destroy(overlay):
    # Overlay disposal guard
    if overlay:
        try:
            overlay.destroy()
        except Exception:
            pass


# ---------------------------
# Action implementations (real UI control)
# ---------------------------

def click(position):
    # Mouse click at given screen pixel coordinates
    x, y = round(int(position[0])), round(int(position[1]))
    screen_width, screen_height = pyautogui.size()
    x = min(max(0, x), screen_width - 1)
    y = min(max(0, y), screen_height - 1)
    print(f" > Clicking at ({x}, {y})")
    overlay = create_action_overlayinew_action_overlay("CLICK", x, y)
    highlight_click(x, y)
    pyautogui.click(x=x, y=y)
    if overlay:
        overlay.after(300, lambda: safe_destroy(overlay))


def input_text(position, value):
    # Focus element via click and type text
    x, y = round(int(position[0])), round(int(position[1]))
    print(f" > Typing: '{value}'")
    overlay = create_action_overlay("TYPE", x, y)
    highlight_click(x, y)
    pyautogui.click(x=x, y=y)
    time.sleep(0.2)
    pyautogui.write(str(value), interval=0.01)
    if overlay:
        overlay.after(500, lambda: safe_destroy(overlay))


def select(position):
    # Alias for click
    click(position)


def hover(position):
    # Hover effect with cursor motion
    x, y = round(int(position[0])), round(int(position[1]))
    overlay = create_action_overlay("HOVER", x, y, color="blue")
    highlight_click(x, y)
    if overlay:
        overlay.after(300, lambda: safe_destroy(overlay))


def answer(value):
    # Console response action
    print(f"[bold cyan]ASSISTANT:[/bold cyan] {value}")


def enter():
    # Enter key press action
    print(" > Pressing Enter")
    pyautogui.press("enter")


def scroll(value):
    # Vertical scroll action
    direction = str(value).lower()
    print(f" > Scrolling {direction}")
    clicks = -10 if "down" in direction else 10
    if "right" in direction or "left" in direction:
        return
    pyautogui.scroll(clicks)


def select_text(start_pos, end_pos):
    # Drag-select text from start to end
    x1, y1 = round(int(start_pos[0])), round(int(start_pos[1]))
    x2, y2 = round(int(end_pos[0])), round(int(end_pos[1]))
    print(f" > Selecting text from ({x1},{y1}) to ({x2},{y2})")
    overlay = create_action_overlay("SELECT", x1, y1)
    highlight_click(x1, y1)
    pyautogui.moveTo(x1, y1)
    pyautogui.mouseDown()
    pyautogui.moveTo(x2, y2, duration=0.5)
    pyautogui.mouseUp()
    if overlay:
        overlay.after(300, lambda: safe_destroy(overlay))


def copy(text):
    # Clipboard copy action
    import pyperclip

    print(" > Copying text to clipboard")
    pyperclip.copy(str(text))


def finished():
    # Terminal output for completion
    print("[bold green]Task Finished successfully.[/bold green]")


def wait():
    # Fixed delay action
    print(" > Waiting...")
    time.sleep(3)


def call_user():
    # Human intervention request action
    print("[bold red]I need human help![/bold red]")


ACTION_MAP = {
    "CLICK": {"func": click, "args": ["position"]},
    "INPUT": {"func": input_text, "args": ["position", "value"]},
    "SELECT": {"func": select, "args": ["position"]},
    "HOVER": {"func": hover, "args": ["position"]},
    "ANSWER": {"func": answer, "args": ["value"]},
    "ENTER": {"func": enter, "args": []},
    "SCROLL": {"func": scroll, "args": ["value"]},
    "SELECT_TEXT": {"func": select_text, "args": ["start_pos", "end_pos"]},
    "COPY": {"func": copy, "args": ["text"]},
    "FINISHED": {"func": finished, "args": []},
    "WAIT": {"func": wait, "args": []},
    "CALL_USER": {"func": call_user, "args": []},
}


# ---------------------------
# Prompts: planner and navigator
# ---------------------------

PLANNER_SYSTEM_PROMPT = """
Role: GUI agent. Goal: {query}

Environment hints:
- Platform is macOS. Menu bar is at the top. Dock is typically at the bottom or side.

Constraints:
- If the last action did not change the screen, avoid repeating the same action and same location.
- After repeated failures, try a different strategy (different target, scroll, open menu) or request help.
- If the goal is achieved, output FINISHED.
- If uncertain after multiple attempts, output CALL_USER.

Output format (must match):
Plan: <Short strategy, 1-2 sentences>
Action: <CLICK|INPUT|SCROLL|ENTER|ANSWER|FINISHED|CALL_USER>
"""

NAV_SYSTEM_PROMPT = """
Role: GUI navigator.

Return JSON only, no extra text.

The JSON must always include:
- "action": one of ["CLICK","INPUT","SCROLL","ENTER","ANSWER","FINISHED","CALL_USER"]
- "position": [x,y] for CLICK or INPUT, else null
- "value": string for INPUT, SCROLL, ANSWER, else null

Coordinates:
- Use 0-1000 scale relative to the provided screenshot.

Plan:
{plan}
"""


# ---------------------------
# Audio and logging utilities
# ---------------------------

def play_audio(filename):
    # Play notification audio if available
    path = SCRIPT_DIR / "audio" / filename
    if path.exists():
        try:
            data, samplerate = sf.read(str(path))
            sd.play(data, samplerate)
            sd.wait()
        except Exception:
            pass


def save_history(
        query: str,
        screenshot_scaled: Image.Image,
        plan: str,
        action_json: Dict[str, Any],
        scale_x: float,
        scale_y: float,
):
    # Persist an audit trail plus a screenshot annotated with action position
    try:
        screenshots_dir = SCRIPT_DIR / "screenshots"
        os.makedirs(screenshots_dir, exist_ok=True)
        timestamp = time.strftime("%Y%m%d-%H%M%S")
        log_entry = f"Query: {query}\nPlan: {plan}\nAction: {json.dumps(action_json)}"
        with open(screenshots_dir / "history.txt", "a") as f:
            f.write(f"--- {timestamp} ---\n{log_entry}\n\n")

        img_copy = screenshot_scaled.copy()
        draw = ImageDraw.Draw(img_copy)
        r = 10

        pos = action_json.get("position")
        if isinstance(pos, list) and len(pos) == 2 and all(isinstance(x, (int, float)) for x in pos):
            sx = pos[0] / scale_x
            sy = pos[1] / scale_y
            draw.ellipse((sx - r, sy - r, sx + r, sy + r), outline="red", width=3)

        if (
                isinstance(pos, list)
                and len(pos) == 2
                and all(isinstance(p, list) and len(p) == 2 for p in pos)
                and all(isinstance(x, (int, float)) for p in pos for x in p)
        ):
            p1, p2 = pos
            sx1, sy1 = p1[0] / scale_x, p1[1] / scale_y
            sx2, sy2 = p2[0] / scale_x, p2[1] / scale_y
            draw.ellipse((sx1 - r, sy1 - r, sx1 + r, sy1 + r), outline="red", width=3)
            draw.ellipse((sx2 - r, sy2 - r, sx2 + r, sy2 + r), outline="red", width=3)
            draw.line((sx1, sy1, sx2, sy2), fill="red", width=3)

        img_copy.save(screenshots_dir / f"{timestamp}.png")

    except Exception as e:
        print(f"[dim]Error saving history: {e}[/dim]")


# ---------------------------
# Model invocation utilities
# ---------------------------

def run_model(
        model: Any,
        processor: Any,
        image: Image.Image,
        system_prompt: str,
        user_text: str,
        history: Optional[list] = None,
        max_tokens: int = 256,
        temperature: float = 0.1,
):
    # Single model call using chat template and image slot
    if history is None:
        history = []

    messages = [{"role": "system", "content": [{"type": "text", "text": system_prompt}]}]

    if history:
        hist_text = "Recent attempts:\n" + "\n".join(history[-5:])
        messages.append({"role": "user", "content": [{"type": "text", "text": hist_text}]})

    messages.append({"role": "user", "content": [{"type": "text", "text": user_text}, {"type": "image"}]})

    prompt = processor.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)

    response = generate(
        model,
        processor,
        prompt,
        image,
        max_tokens=max_tokens,
        temperature=temperature,
        verbose=False,
    )
    return response


def scale_position_from_model_to_screen(
        position: Union[list, None],
        scaled_w: int,
        scaled_h: int,
        scale_x: float,
        scale_y: float,
) -> Union[list, None]:
    # Convert 0-1000 or 0-1 normalized coords to screen pixel coordinates
    if not position:
        return None

    def to_scaled_pixels(p):
        if p[0] > 1 and p[0] <= 1000:
            return [p[0] / 1000.0 * scaled_w, p[1] / 1000.0 * scaled_h]
        if p[0] <= 1:
            return [p[0] * scaled_w, p[1] * scaled_h]
        return p

    def scaled_to_raw(p_scaled):
        return [p_scaled[0] * scale_x, p_scaled[1] * scale_y]

    if isinstance(position, list) and len(position) == 2 and isinstance(position[0], list):
        scaled_positions = [to_scaled_pixels(p) for p in position]
        return [scaled_to_raw(p) for p in scaled_positions]

    p_scaled = to_scaled_pixels(position)
    return scaled_to_raw(p_scaled)


# ---------------------------
# Per-step agent logic
# ---------------------------

def process_step(
        model: Any,
        processor: Any,
        query: str,
        history: list,
        recent_action_sigs: Deque[str],
) -> Tuple[str, bool]:
    # Screen capture for planning/navigation and for progress checks
    _, scaled_before, scale_x, scale_y = capture_screen_for_model(max_side=MAX_SCREENSHOT_SIDE)
    scaled_w, scaled_h = scaled_before.size

    # Planning step (higher-level next action decision)
    print("\n[dim]--- Planning ---[/dim]")
    planner_prompt = PLANNER_SYSTEM_PROMPT.format(query=query)

    plan_response = run_model(
        model,
        processor,
        scaled_before,
        planner_prompt,
        "Determine the next step.",
        history=history,
        max_tokens=192,
        temperature=0.15,
    )
    plan_text = plan_response if isinstance(plan_response, str) else getattr(plan_response, "text", str(plan_response))
    plan_text = plan_text.strip()
    print(f"[bold blue]Plan:[/bold blue] {plan_text}")

    if "FINISHED" in plan_text.upper():
        return "FINISHED", True

    if "CALL_USER" in plan_text.upper():
        call_user()
        return "FINISHED", True

    plan_line = normalize_plan(extract_field("Plan", plan_text) or plan_text)
    planner_action = normalize_action(extract_field("Action", plan_text))

    # Navigation step (action JSON production)
    print("[dim]--- Locating ---[/dim]")
    nav_prompt = NAV_SYSTEM_PROMPT.format(plan=plan_line)

    action_data: Optional[Dict[str, Any]] = None
    last_action_text = ""

    # Two attempts: direct JSON, then JSON repair
    for attempt in range(2):
        action_response = run_model(
            model,
            processor,
            scaled_before,
            nav_prompt,
            "Output JSON only.",
            history=[],
            max_tokens=256,
            temperature=0.0,
        )
        action_text = action_response if isinstance(action_response, str) else getattr(action_response, "text", str(action_response))
        last_action_text = action_text

        action_data = find_first_json_object(action_text)
        if isinstance(action_data, dict) and "action" in action_data:
            break

        repair_system = "Return a single valid JSON object only."
        repair_user = (
            "Convert the following into a valid JSON object with keys action, position, value. "
            "Always include action. Return JSON only.\n\n"
            f"{action_text}"
        )
        repair_response = run_model(
            model,
            processor,
            scaled_before,
            repair_system,
            repair_user,
            history=[],
            max_tokens=192,
            temperature=0.0,
        )
        repair_text = repair_response if isinstance(repair_response, str) else getattr(repair_response, "text", str(repair_response))
        action_data = find_first_json_object(repair_text)
        if isinstance(action_data, dict) and "action" in action_data:
            break

    # Schema validation and fallback behavior
    if not isinstance(action_data, dict):
        print(f"[red]Navigator output did not contain a JSON object.[/red]\n{last_action_text}")
        return f"Failed JSON | plan={plan_line}", False

    if "action" not in action_data:
        if planner_action:
            action_data["action"] = planner_action
        else:
            print(f"[red]Missing 'action' in JSON and no planner fallback.[/red]\n{action_data}")
            return f"Failed JSON missing action | plan={plan_line}", False

    act_key = normalize_action(str(action_data.get("action", "")))

    # Basic action whitelist validation
    if act_key not in ACTION_MAP and act_key not in {"FINISHED", "CALL_USER"}:
        print(f"[red]Invalid action in JSON:[/red] {act_key}")
        return f"Invalid action | {act_key} | plan={plan_line}", False

    # Coordinate scaling from model image space to real screen pixels
    if "position" in action_data and action_data["position"]:
        action_data["position"] = scale_position_from_model_to_screen(
            action_data["position"],
            scaled_w=scaled_w,
            scaled_h=scaled_h,
            scale_x=scale_x,
            scale_y=scale_y,
        )

    # Repeat action detection (prevents infinite clicking)
    sig = action_signature(action_data)
    recent_action_sigs.append(sig)
    repeats = sum(1 for s in recent_action_sigs if s == sig)

    if repeats >= REPEAT_ACTION_LIMIT and act_key in {"CLICK", "INPUT", "SELECT", "HOVER"}:
        print(f"[bold red]Repeat guard triggered:[/bold red] {sig}")
        call_user()
        return "FINISHED", True

    if act_key == "FINISHED":
        finished()
        return "FINISHED", True

    if act_key == "CALL_USER":
        call_user()
        return "FINISHED", True

    if act_key not in ACTION_MAP:
        print(f"[red]Unknown action:[/red] {act_key}")
        return f"Unknown action | {act_key} | plan={plan_line}", False

    # Execute action with argument mapping
    func_info = ACTION_MAP[act_key]
    kwargs: Dict[str, Any] = {}

    if "position" in func_info["args"]:
        kwargs["position"] = action_data.get("position")
    if "value" in func_info["args"]:
        kwargs["value"] = action_data.get("value")
    if "text" in func_info["args"]:
        kwargs["text"] = action_data.get("value")
    if "start_pos" in func_info["args"]:
        kwargs["start_pos"] = action_data["position"][0]
        kwargs["end_pos"] = action_data["position"][1]

    func_info["func"](**kwargs)

    # Post-action settle and progress measurement
    time.sleep(POST_ACTION_SETTLE_SECONDS)
    _, scaled_after, _, _ = capture_screen_for_model(max_side=MAX_SCREENSHOT_SIDE)
    diff_ratio = screen_change_ratio(scaled_before, scaled_after)
    changed = diff_ratio >= SCREEN_CHANGE_DIFF_RATIO_THRESHOLD

    action_data["meta"] = {"screen_changed": changed, "diff_ratio": round(diff_ratio, 6)}
    save_history(
        query=query,
        screenshot_scaled=scaled_before,
        plan=plan_text,
        action_json=action_data,
        scale_x=scale_x,
        scale_y=scale_y,
    )

    return f"Executed | plan={plan_line} | action={sig} | changed={changed} | diff={diff_ratio:.6f}", changed


# ---------------------------
# Main loop
# ---------------------------

def main():
    print("[bold green]MLX GUI Agent Initializing...[/bold green]")
    print(f"Loading Model: {MODEL_PATH}")

    # Context and attention window restrictions to reduce peak buffer allocation
    strict_config = {
        "max_position_embeddings": 4096,
        "sliding_window": 4096,
        "use_sliding_window": True,
    }

    model, processor = load(
        MODEL_PATH,
        trust_remote_code=True,
        processor_kwargs={"min_pixels": MIN_PIXELS, "max_pixels": MAX_PIXELS},
        model_config=strict_config,
    )

    cfg = getattr(model, "config", {})
    print(
        "Model loaded. "
        f"max_position_embeddings={cfg_get(cfg, 'max_position_embeddings')}, "
        f"sliding_window={cfg_get(cfg, 'sliding_window')}, "
        f"use_sliding_window={cfg_get(cfg, 'use_sliding_window')}"
    )

    play_audio("ask.wav")

    while True:
        try:
            query = Prompt.ask("\n[bold yellow]What should I do?[/bold yellow] (or 'exit')")
            if query.lower() in ["exit", "quit"]:
                break

            play_audio("ok.wav")
            history: list = []
            recent_action_sigs: Deque[str] = deque(maxlen=12)
            no_progress_count = 0

            for i in range(MAX_STEPS):
                print(f"\n[Step {i + 1}/{MAX_STEPS}]")
                result, changed = process_step(model, processor, query, history, recent_action_sigs)
                history.append(result)

                # Cache clear hook for MLX
                if hasattr(mx, "clear_cache"):
                    mx.clear_cache()

                if result == "FINISHED":
                    play_audio("task_completed.wav")
                    break

                if not changed:
                    no_progress_count += 1
                else:
                    no_progress_count = 0

                # Fail-safe stop after repeated no-progress iterations
                if no_progress_count >= NO_PROGRESS_LIMIT:
                    print("[bold red]No progress detected for multiple steps.[/bold red]")
                    call_user()
                    play_audio("task_completed.wav")
                    break

                time.sleep(0.6)

        except KeyboardInterrupt:
            print("\nStopped.")
            continue
        except Exception as e:
            print(f"[red]Critical Error:[/red] {e}")


if __name__ == "__main__":
    main()
