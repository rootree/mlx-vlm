# Autonomous GUI Agent - User Guide

## What is This?

The Autonomous GUI Agent is an AI-powered assistant that can control your computer's GUI (Graphical User Interface) autonomously. It uses vision models to see your screen and takes actions based on natural language instructions.

## How to Run

```bash
# From anywhere on your system
python3 /Users/churaiv/IdeaProjects/mlx-vlm/computer_use/autonomous_gui_agent.py

# Or from the project root
cd /Users/churaiv/IdeaProjects/mlx-vlm
python3 computer_use/autonomous_gui_agent.py

# Or from the computer_use directory
cd /Users/churaiv/IdeaProjects/mlx-vlm/computer_use
python3 autonomous_gui_agent.py
```

## What Happens When You Start

1. **Models Load**: The script loads two AI models:
   - `Qwen2.5-VL-7B-Instruct-4bit` - The planner that understands tasks
   - `ShowUI-2B-bf16` - The GUI agent that finds UI elements

2. **Audio Prompt**: You'll hear an audio notification (if audio files are present)

3. **Prompt**: You'll see:
   ```
   Screen Navigation Assistant
   Type 'exit' to quit
   
   What would you like me to do?:
   ```

## How to Use - Natural Language Commands

The agent accepts **natural language instructions** - just describe what you want it to do!

### Example Commands (What You Can Say)

#### Web Browsing
```
Open Safari browser, navigate to google.com, and search for weather

Open Chrome and go to youtube.com

Navigate to github.com and search for "mlx-vlm"

Go to reddit.com, search for Python tutorials
```

#### Application Control
```
Open the Calculator app and calculate 25 * 48

Open Notes and create a new note with the text "Meeting at 3pm"

Open System Preferences and check the battery status

Launch Spotify and play my favorite playlist
```

#### File Operations
```
Open Finder and navigate to Documents folder

Create a new folder called "Projects" on the Desktop

Open TextEdit and save a new file called "todo.txt"
```

#### Multi-Step Tasks
```
Open Mail, compose a new email to john@example.com with subject "Meeting"

Open Calendar and create an event for tomorrow at 2pm

Take a screenshot and save it to Desktop
```

#### Information Retrieval
```
What is the current battery percentage?

Read the text from the notification on screen

What applications are currently running?
```

## Available Actions (What the AI Can Do)

The AI can perform these actions automatically:

1. **CLICK** - Click on buttons, links, icons
2. **INPUT** - Type text into fields
3. **SELECT** - Select UI elements
4. **HOVER** - Hover over elements
5. **ANSWER** - Respond with information it sees
6. **ENTER** - Press the Enter key
7. **SCROLL** - Scroll up, down, left, or right
8. **SELECT_TEXT** - Select text on screen
9. **COPY** - Copy text to clipboard
10. **WAIT** - Wait 5 seconds for page loads
11. **FINISHED** - Marks task as complete
12. **CALL_USER** - Asks for your help if stuck

## How the Agent Works

### The Process

1. **Takes Screenshot** - Captures your current screen (1512x982 resolution)
2. **Plans Action** - The planner model decides what to do next
3. **Finds UI Element** - The GUI agent locates the specific element to interact with
4. **Executes Action** - Performs the action (click, type, etc.)
5. **Visual Feedback** - Shows a colored overlay on the action location
6. **Saves History** - Records screenshot and actions to `screenshots/` folder
7. **Repeats** - Continues until task is complete or needs help

### Iterative Mode

- The agent works in cycles, asking for new tasks every 3 actions
- Or when it finishes/needs help
- Type `exit` to quit at any prompt

## Visual Feedback

When the agent takes an action, you'll see:
- **Red circle overlay** showing where it's clicking/typing
- **Animated cursor movement** to the target location
- **Action label** (e.g., "CLICK", "TYPE", "SCROLL")
- **Console output** showing what it's thinking and doing

## Output & Logs

### Screenshots
Saved to: `computer_use/screenshots/`
- Format: `screenshot_YYYYMMDD-HHMMSS.png`
- Includes a red dot showing where action was taken

### Navigation History
Saved to: `computer_use/navigation_history.csv`
- Columns: Query, Response, Screenshot Path
- CSV format for easy analysis

### Console Output
```
Planner response:
 Thought: I need to open Safari first
 Action: CLICK on the Safari icon in the dock

GUI Agent Response:
 {'action': 'CLICK', 'value': None, 'position': [740, 29]}

Executing action: CLICK
Clicking at position (740, 29)
```

## Special Commands

### Exit the Program
```
exit
```
Type this at any prompt to quit the agent.

### When Agent Asks for Help
If the agent can't complete a task, it will:
1. Say `CALL_USER` in the response
2. Ask: "What would you like me to do?"
3. You can provide clarification or a new task

## Tips for Best Results

### ✅ DO

- **Be specific**: "Open Safari and go to google.com" is better than "search google"
- **One task at a time**: Start simple, build up to complex tasks
- **Wait for completion**: Let the agent finish before giving new instructions
- **Use common app names**: "Safari", "Chrome", "Finder", "Mail"

### ❌ DON'T

- **Don't interrupt**: Let the agent complete its action cycle
- **Avoid ambiguity**: "Open the browser" → Which one? Say "Safari" or "Chrome"
- **Don't expect perfection**: The AI is probabilistic, it may make mistakes
- **Avoid system-level changes**: Don't ask it to modify system settings unsafely

## Example Session

```
Screen Navigation Assistant
Type 'exit' to quit

What would you like me to do?: Open Calculator and compute 25 * 48

Planner response:
 Thought: I need to open the Calculator app first
 Action: CLICK on Calculator in the dock

Executing action: CLICK
Clicking at position (850, 1050)

Planner response:
 Thought: Now I need to click 2
 Action: CLICK on the "2" button

Executing action: CLICK
[... continues clicking buttons ...]

Task completed successfully!

What would you like me to do?: exit
```

## Troubleshooting

### "Audio file not found"
- This is just a warning, the script will continue
- Audio files provide sound feedback but aren't required

### "PyAutoGUI fail-safe triggered"
- Move your mouse away from screen corners
- This is a safety feature - fixed in current version

### Agent seems stuck
- Wait for it to use WAIT or CALL_USER
- You can restart and try again with clearer instructions

### Screen resolution issues
- Script resizes to 1512x982 for processing
- Should work on any screen size

## Models Used

### Qwen2.5-VL-7B-Instruct-4bit (Planner)
- **Purpose**: Understands your task and plans actions
- **Size**: ~4GB (quantized)
- **Downloads**: First run only

### ShowUI-2B-bf16 (GUI Agent)
- **Purpose**: Locates UI elements on screen
- **Size**: ~4GB
- **Downloads**: First run only

## Requirements

- **macOS** (uses PyAutoGUI for Mac)
- **Python 3.14+**
- **MLX** (Apple Silicon optimized)
- **Screen recording permissions** (required)
- **Accessibility permissions** (required)

## Permissions Setup

The script needs these macOS permissions:

1. **Screen Recording**: System Preferences → Security & Privacy → Screen Recording
2. **Accessibility**: System Preferences → Security & Privacy → Accessibility

Grant access to Terminal or your Python executable.

## Safety Features

1. **Fail-safe**: PyAutoGUI safety (move mouse to corner to stop)
2. **Bounds checking**: All coordinates validated
3. **Error handling**: Graceful degradation
4. **History logging**: All actions recorded
5. **User override**: Can ask for help with CALL_USER

## Advanced Usage

### Custom System Prompts
The `PLANNER_SYSTEM_PROMPT` defines available actions. You can modify it in the code.

### Adjust Wait Times
Edit the `time.sleep(1)` in `process_command()` to change screenshot delay.

### Change Screenshot Resolution
Modify `WIDTH = 1512` and `HEIGHT = 982` at the top of the script.

### Disable Audio
Comment out the `play_audio()` calls or delete audio files.

## What's Next?

After getting comfortable with basic commands, try:

1. **Multi-step workflows**: "Open Notes, create a new note, and write a shopping list"
2. **Web research**: "Search Wikipedia for AI history and summarize the first paragraph"
3. **Data entry**: "Open Spreadsheet and fill in these values: ..."
4. **Automation**: "Check my calendar and tell me what meetings I have today"

---

## Quick Reference

| You Type | Agent Does |
|----------|------------|
| `Open Safari` | Clicks Safari icon |
| `Navigate to google.com` | Types URL + Enter |
| `Search for weather` | Types in search box + Enter |
| `Click the first result` | Finds and clicks link |
| `Scroll down` | Scrolls page down |
| `Type "Hello"` | Types text in focused field |
| `Press Enter` | Presses Enter key |
| `Copy this text` | Selects and copies |
| `exit` | Quits the program |

---

**Ready to try? Run the script and give it a task!** 🚀
