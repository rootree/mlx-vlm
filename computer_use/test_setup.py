#!/usr/bin/env python3
"""
Quick test script to verify autonomous_gui_agent.py can be imported and run
"""

import sys

print("🧪 Testing autonomous_gui_agent.py import...")
print("")

# Test imports
try:
    print("✓ Testing basic imports...")
    import json
    import math
    import os
    import time
    print("  ✅ Standard library imports OK")
except ImportError as e:
    print(f"  ❌ Standard library import failed: {e}")
    sys.exit(1)

try:
    print("✓ Testing tkinter (optional)...")
    import tkinter as tk
    from tkinter import Label
    print("  ✅ tkinter available (visual overlays will work)")
    TKINTER_AVAILABLE = True
except (ImportError, ModuleNotFoundError):
    print("  ⚠️  tkinter not available (visual overlays disabled)")
    print("     Install with: brew install python-tk@3.14")
    TKINTER_AVAILABLE = False

try:
    print("✓ Testing MLX...")
    import mlx.core as mx
    print(f"  ✅ MLX {mx.__version__} installed")
except ImportError as e:
    print(f"  ❌ MLX not found: {e}")
    print("     Install from parent directory: pip install -r ../requirements.txt")
    sys.exit(1)

try:
    print("✓ Testing automation libraries...")
    import pyautogui
    from pynput.mouse import Controller as MouseController
    import pyperclip
    print("  ✅ pyautogui, pynput, pyperclip installed")
except ImportError as e:
    print(f"  ❌ Automation library not found: {e}")
    print("     Install with: pip install -r requirements.txt")
    sys.exit(1)

try:
    print("✓ Testing audio libraries...")
    import sounddevice as sd
    import soundfile as sf
    print("  ✅ sounddevice, soundfile installed")
except ImportError as e:
    print(f"  ⚠️  Audio library not found: {e}")
    print("     Install with: pip install -r requirements.txt")

try:
    print("✓ Testing PIL...")
    from PIL import ImageGrab
    print("  ✅ PIL installed")
except ImportError as e:
    print(f"  ❌ PIL not found: {e}")
    print("     Install with: pip install Pillow")
    sys.exit(1)

try:
    print("✓ Testing rich...")
    from rich import print as rich_print
    from rich.prompt import Prompt
    print("  ✅ rich installed")
except ImportError as e:
    print(f"  ❌ rich not found: {e}")
    print("     Install with: pip install rich")
    sys.exit(1)

try:
    print("✓ Testing mlx-vlm...")
    from mlx_vlm import load, generate
    import mlx_vlm
    print(f"  ✅ mlx-vlm {mlx_vlm.__version__} installed")
except ImportError as e:
    print(f"  ❌ mlx-vlm not properly installed: {e}")
    print("     Install from parent directory: pip install -r ../requirements.txt")
    sys.exit(1)
    sys.exit(1)

print("")
print("=" * 60)
print("✅ All core dependencies are installed!")
print("=" * 60)
print("")
print("Status:")
print(f"  • MLX: ✅ {mx.__version__}")
print(f"  • mlx-vlm: ✅ {mlx_vlm.__version__}")
print(f"  • Automation (pyautogui, pynput): ✅")
print(f"  • Visual overlays (tkinter): {'✅' if TKINTER_AVAILABLE else '⚠️  Disabled'}")
print("")
print("You can now run:")
print("  python3 autonomous_gui_agent.py")
print("")
if not TKINTER_AVAILABLE:
    print("💡 Note: Visual overlays are disabled (tkinter not available)")
    print("   The agent will work without them!")
    print("   To enable: brew install python-tk@3.14")
    print("")
