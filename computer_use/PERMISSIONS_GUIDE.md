# macOS Permissions Setup Guide

## Overview
This guide will walk you through setting up all necessary macOS permissions for the Computer Use application to function properly.

---

## 📋 Prerequisites

- macOS 10.15 (Catalina) or later
- Python 3.8+ installed
- Terminal access
- Administrator password

---

## 🔐 Required Permissions

The application requires three main permissions:

1. **Screen Recording** - To capture screenshots for visual analysis
2. **Accessibility** - To control mouse and keyboard
3. **Microphone** - To capture voice commands (for voice control version only)

---

## 🚀 Step-by-Step Setup

### Step 1: Find Your Python Path

First, identify which Python executable you're using:

```bash
# For standard Python
which python3

# For virtual environment (activate it first)
source /path/to/your/venv/bin/activate
which python3

# Common paths:
# - Homebrew: /opt/homebrew/bin/python3
# - System: /usr/bin/python3
# - venv: /Users/yourname/path/to/venv/bin/python3
```

**Copy this path** - you'll need it for the next steps.

---

### Step 2: Grant Screen Recording Permission

#### Why: Allows the app to capture your screen for visual analysis

**Steps:**

1. Open **System Settings** (macOS Ventura+) or **System Preferences** (older versions)

2. Navigate to:
   ```
   Privacy & Security → Screen Recording
   ```

3. Click the **lock icon** 🔒 at the bottom-left and enter your password to unlock

4. Click the **"+"** button to add an application

5. **Option A - Add Python executable:**
   - Press `Cmd + Shift + G` to open "Go to folder" dialog
   - Paste your Python path (from Step 1), removing the filename
     - Example: If path is `/opt/homebrew/bin/python3`, paste `/opt/homebrew/bin/`
   - Select the `python3` executable
   - Click "Open"

6. **Option B - Add Terminal (easier but less secure):**
   - Navigate to `/Applications/Utilities/`
   - Select `Terminal.app`
   - Click "Open"

7. **Enable the checkbox** next to the added application

8. **Quit and restart Terminal** completely (Cmd+Q, not just close window)

#### Testing:
```bash
python3 -c "from PIL import ImageGrab; img = ImageGrab.grab(); print('✓ Screen recording works! Image size:', img.size)"
```

If you see the image size printed, screen recording is working!

---

### Step 3: Grant Accessibility Permission

#### Why: Allows the app to control mouse and keyboard

**Steps:**

1. Open **System Settings** → **Privacy & Security** → **Accessibility**

2. Click the **lock icon** 🔒 and enter your password

3. Click the **"+"** button

4. Add your Python executable or Terminal (same as Step 2)

5. **Enable the checkbox** next to the added application

6. **Restart Terminal**

#### Testing:
```bash
python3 -c "import pyautogui; pyautogui.moveTo(200, 200); print('✓ Mouse control works!')"
```

Your mouse should move to position (200, 200)!

---

### Step 4: Grant Microphone Permission (For Voice Control)

#### Why: Allows the voice control version to capture your voice commands

**Steps:**

1. Open **System Settings** → **Privacy & Security** → **Microphone**

2. Click the **lock icon** 🔒 and enter your password

3. Click the **"+"** button

4. Add your Python executable or Terminal

5. **Enable the checkbox**

6. **Restart Terminal**

#### Testing:
```bash
python3 -c "import sounddevice as sd; print('Available audio devices:'); print(sd.query_devices()); print('✓ Microphone access works!')"
```

You should see a list of audio devices!

---

## 🔧 Troubleshooting

### Problem: "+" Button is Greyed Out

**Solution:**
- Click the **lock icon** 🔒 at the bottom-left of the Privacy settings
- Enter your password to unlock
- The "+" button should now be clickable

---

### Problem: macOS Says "This app cannot be opened"

**Solution 1 - Run and Allow:**
1. Try running your script once (it will fail)
2. Immediately go to **System Settings** → **Privacy & Security**
3. Scroll down - you should see a message: "python3 was blocked"
4. Click **"Open Anyway"** or **"Allow"**
5. Re-run your script

**Solution 2 - Disable Gatekeeper temporarily:**
```bash
# Disable (requires password)
sudo spctl --master-disable

# After adding permissions, re-enable
sudo spctl --master-enable
```

---

### Problem: Can't Find Python Executable in Finder

**Solution:**
1. Open Terminal
2. Run `which python3` to get the full path
3. Copy the path (e.g., `/opt/homebrew/bin/python3`)
4. In Finder, press `Cmd + Shift + G`
5. Paste the directory path without the filename:
   - If path is `/opt/homebrew/bin/python3`
   - Paste `/opt/homebrew/bin/`
6. You should now see the `python3` file

---

### Problem: Permission Still Not Working After Setup

**Solution 1 - Complete Terminal Restart:**
```bash
# Quit Terminal completely
# Press Cmd+Q (not just close the window)
# Re-open Terminal
# Try your script again
```

**Solution 2 - Reset Privacy Database:**
```bash
# This will reset ALL privacy settings (you'll need to re-grant everything)
tccutil reset All

# Or reset specific permissions:
tccutil reset ScreenCapture
tccutil reset Accessibility
tccutil reset Microphone
```

After reset, repeat Steps 2-4 to re-grant permissions.

**Solution 3 - System Restart:**
- Save your work
- Restart your Mac
- After restart, check that permissions are still enabled
- Try your script again

---

### Problem: "Operation not permitted" Error

This usually means one or more permissions are not properly set.

**Checklist:**
- [ ] Screen Recording permission is enabled
- [ ] Accessibility permission is enabled
- [ ] Microphone permission is enabled (if using voice)
- [ ] Terminal/Python was completely restarted after granting permissions
- [ ] The correct Python executable is added (use `which python3` to verify)

---

### Problem: Works in Terminal but Not in Virtual Environment

**Solution:**
1. Activate your virtual environment
2. Find the venv Python path:
   ```bash
   source /path/to/venv/bin/activate
   which python3
   ```
3. Add THIS specific Python path to permissions (not the system Python)
4. The path should look like: `/Users/yourname/path/venv/bin/python3`

---

## ✅ Verification Script

Run this comprehensive test to verify all permissions:

```bash
cd /Users/churaiv/IdeaProjects/mlx-vlm/computer_use

# Create verification script
cat > verify_permissions.py << 'EOF'
#!/usr/bin/env python3
"""Verify all required permissions are granted"""

print("=" * 60)
print("🔍 Checking macOS Permissions")
print("=" * 60)

# Test 1: Screen Recording
print("\n1. Testing Screen Recording...")
try:
    from PIL import ImageGrab
    img = ImageGrab.grab()
    print(f"   ✓ Screen recording works! Captured {img.size[0]}x{img.size[1]} screen")
except Exception as e:
    print(f"   ✗ Screen recording failed: {e}")
    print("   → Fix: Add Python to Privacy & Security → Screen Recording")

# Test 2: Mouse/Keyboard Control (Accessibility)
print("\n2. Testing Accessibility (Mouse Control)...")
try:
    import pyautogui
    current_pos = pyautogui.position()
    print(f"   ✓ Mouse control works! Current position: {current_pos}")
except Exception as e:
    print(f"   ✗ Accessibility failed: {e}")
    print("   → Fix: Add Python to Privacy & Security → Accessibility")

# Test 3: Microphone (optional)
print("\n3. Testing Microphone Access...")
try:
    import sounddevice as sd
    devices = sd.query_devices()
    print(f"   ✓ Microphone access works! Found {len(devices)} audio devices")
except Exception as e:
    print(f"   ✗ Microphone failed: {e}")
    print("   → Fix: Add Python to Privacy & Security → Microphone")

# Test 4: MLX-VLM
print("\n4. Testing MLX-VLM...")
try:
    from mlx_vlm import load
    print("   ✓ MLX-VLM imported successfully")
except Exception as e:
    print(f"   ✗ MLX-VLM import failed: {e}")
    print("   → Fix: pip install mlx-vlm")

# Test 5: Torchvision
print("\n5. Testing Torchvision...")
try:
    import torchvision
    print(f"   ✓ Torchvision available: {torchvision.__version__}")
except Exception as e:
    print(f"   ✗ Torchvision import failed: {e}")
    print("   → Fix: pip install torchvision --index-url https://download.pytorch.org/whl/cpu")

print("\n" + "=" * 60)
print("✅ Verification Complete!")
print("=" * 60)
EOF

# Run the verification
python3 verify_permissions.py
```

---

## 📞 Still Having Issues?

If you're still experiencing problems after following this guide:

1. **Check the main README troubleshooting section** for additional solutions
2. **Review macOS Console logs:**
   - Open `Console.app`
   - Filter for "python" or "accessibility"
   - Look for permission-related errors
3. **Create an issue** on GitHub with:
   - Your macOS version (`sw_vers`)
   - Your Python version (`python3 --version`)
   - The exact error message
   - Output of `which python3`
   - Screenshot of your Privacy & Security settings

---

## 🎯 Quick Reference

| Permission Type | Location | Purpose | Test Command |
|----------------|----------|---------|--------------|
| Screen Recording | Privacy & Security → Screen Recording | Capture screen | `python3 -c "from PIL import ImageGrab; ImageGrab.grab()"` |
| Accessibility | Privacy & Security → Accessibility | Mouse/Keyboard control | `python3 -c "import pyautogui; pyautogui.position()"` |
| Microphone | Privacy & Security → Microphone | Voice commands | `python3 -c "import sounddevice; sounddevice.query_devices()"` |

---

<p align="center">
  <i>Once all permissions are granted, you're ready to use Computer Use with MLX-VLM! 🚀</i>
</p>
