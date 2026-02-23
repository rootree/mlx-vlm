#!/usr/bin/env python3
"""Verify all required macOS permissions are granted for Computer Use"""

print("=" * 60)
print("🔍 Checking macOS Permissions for Computer Use")
print("=" * 60)

all_passed = True

# Test 1: Screen Recording
print("\n1. Testing Screen Recording Permission...")
try:
    from PIL import ImageGrab
    img = ImageGrab.grab()
    print(f"   ✓ Screen recording works! Captured {img.size[0]}x{img.size[1]} screen")
except Exception as e:
    print(f"   ✗ Screen recording FAILED: {e}")
    print("   → Fix: System Settings → Privacy & Security → Screen Recording")
    print("          Add your Python executable or Terminal and enable it")
    all_passed = False

# Test 2: Mouse/Keyboard Control (Accessibility)
print("\n2. Testing Accessibility Permission (Mouse Control)...")
try:
    import pyautogui
    current_pos = pyautogui.position()
    print(f"   ✓ Mouse control works! Current position: {current_pos}")
except Exception as e:
    print(f"   ✗ Accessibility FAILED: {e}")
    print("   → Fix: System Settings → Privacy & Security → Accessibility")
    print("          Add your Python executable or Terminal and enable it")
    all_passed = False

# Test 3: Microphone (optional for voice control)
print("\n3. Testing Microphone Access (for voice control)...")
try:
    import sounddevice as sd
    devices = sd.query_devices()
    input_devices = [d for d in devices if d['max_input_channels'] > 0]
    print(f"   ✓ Microphone access works! Found {len(input_devices)} input devices")
except Exception as e:
    print(f"   ⚠ Microphone access failed: {e}")
    print("   → Note: Only required for voice control features")
    print("   → Fix: System Settings → Privacy & Security → Microphone")

# Test 4: Required Python Packages
print("\n4. Testing Required Python Packages...")

packages_to_test = [
    ("mlx-vlm", "mlx_vlm"),
    ("Pillow", "PIL"),
    ("pyautogui", "pyautogui"),
    ("pynput", "pynput"),
    ("rich", "rich"),
    ("sounddevice", "sounddevice"),
    ("soundfile", "soundfile"),
]

missing_packages = []
for package_name, import_name in packages_to_test:
    try:
        __import__(import_name)
        print(f"   ✓ {package_name} installed")
    except ImportError:
        print(f"   ✗ {package_name} NOT installed")
        missing_packages.append(package_name)
        all_passed = False

if missing_packages:
    print(f"\n   → Fix: pip install {' '.join(missing_packages)}")

# Test 5: Torchvision
print("\n5. Testing Torchvision (required for Qwen2.5-VL model)...")
try:
    import torchvision
    print(f"   ✓ Torchvision installed: v{torchvision.__version__}")
except ImportError:
    print(f"   ✗ Torchvision NOT installed")
    print("   → Fix: pip install torchvision --index-url https://download.pytorch.org/whl/cpu")
    all_passed = False

# Test 6: MLX Framework
print("\n6. Testing MLX Framework...")
try:
    import mlx.core as mx
    # Test basic MLX operation
    test_array = mx.array([1, 2, 3])
    print(f"   ✓ MLX framework working! Test array: {test_array}")
except Exception as e:
    print(f"   ✗ MLX framework failed: {e}")
    print("   → Fix: pip install mlx")
    all_passed = False

# Summary
print("\n" + "=" * 60)
if all_passed:
    print("✅ ALL TESTS PASSED!")
    print("   You're ready to use Computer Use with MLX-VLM! 🚀")
else:
    print("⚠️  SOME TESTS FAILED")
    print("   Please follow the fix instructions above")
    print("\n   Common fixes:")
    print("   1. Restart Terminal completely after granting permissions")
    print("   2. Make sure you added the correct Python executable")
    print("      Run: which python3")
    print("   3. Check PERMISSIONS_GUIDE.md for detailed instructions")
print("=" * 60)

# Exit code
import sys
sys.exit(0 if all_passed else 1)
