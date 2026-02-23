#!/usr/bin/env python3
"""
Quick test to verify the model can load without torchvision errors
"""

import sys
import os

# Suppress transformers warnings
os.environ["TRANSFORMERS_NO_ADVISORY_WARNINGS"] = "1"

print("🧪 Testing Qwen2.5-VL model loading...")
print("")

try:
    print("Importing mlx_vlm...")
    from mlx_vlm import load
    print("✅ mlx_vlm imported")
except ImportError as e:
    print(f"❌ Failed to import mlx_vlm: {e}")
    sys.exit(1)

print("")
print("🔄 Attempting to load model with trust_remote_code=True...")
print("This will download the model if not cached (~5GB)")
print("")

try:
    model, processor = load(
        "mlx-community/Qwen2.5-VL-7B-Instruct-4bit",
        trust_remote_code=True
    )
    print("")
    print("=" * 60)
    print("✅ SUCCESS! Model loaded without torchvision!")
    print("=" * 60)
    print("")
    print("The autonomous_gui_agent.py should now work!")
    print("")
except Exception as e:
    print("")
    print("=" * 60)
    print(f"❌ ERROR: {e}")
    print("=" * 60)
    print("")
    import traceback
    traceback.print_exc()
    sys.exit(1)
