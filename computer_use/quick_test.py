import json
from pathlib import Path
from huggingface_hub import snapshot_download

# 1. Locate the model config
model_id = "mlx-community/Qwen2.5-VL-7B-Instruct-4bit"
print(f"Locating {model_id}...")
model_path = snapshot_download(repo_id=model_id)
config_path = Path(model_path) / "config.json"

# 2. Load the current (broken) config
with open(config_path, 'r') as f:
    config = json.load(f)

print("Patching configuration...")

# FIX 1: Set Context Limit to 4096 to prevent 53GB Memory Crash
# (Down from default 32768)
config["max_position_embeddings"] = 4096

# FIX 2: Restore rope_scaling to valid dictionary to fix AttributeError
# These are the correct default values for Qwen2.5-VL-7B
config["rope_scaling"] = {
    "type": "default",
    "rope_type": "default",
    "mrope_section": [16, 24, 24]
}

# 3. Save the fixed config
with open(config_path, 'w') as f:
    json.dump(config, f, indent=2)

print(f"SUCCESS: Fixed config at {config_path}")
print("You can now run your main agent script.")