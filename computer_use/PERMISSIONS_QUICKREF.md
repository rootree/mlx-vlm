# 🎯 macOS Permissions Quick Reference Card

## Prerequisites
```bash
# Find your Python path
which python3

# Example outputs:
# /opt/homebrew/bin/python3         (Homebrew)
# /usr/bin/python3                  (System)
# /Users/you/venv/bin/python3       (Virtual Env)
```

---

## 📋 3 Required Permissions

### 1. Screen Recording 📸
**Location:** System Settings → Privacy & Security → **Screen Recording**

**What to add:** Your Python path OR Terminal.app

**Test:**
```bash
python3 -c "from PIL import ImageGrab; ImageGrab.grab(); print('✓ Works!')"
```

---

### 2. Accessibility 🖱️
**Location:** System Settings → Privacy & Security → **Accessibility**

**What to add:** Your Python path OR Terminal.app

**Test:**
```bash
python3 -c "import pyautogui; pyautogui.position(); print('✓ Works!')"
```

---

### 3. Microphone 🎤 (Optional - Voice Control Only)
**Location:** System Settings → Privacy & Security → **Microphone**

**What to add:** Your Python path OR Terminal.app

**Test:**
```bash
python3 -c "import sounddevice; sounddevice.query_devices(); print('✓ Works!')"
```

---

## 🔧 How to Add Python Executable

### Method 1: Drag & Drop (Easiest)
1. Press `Cmd + Shift + G` in Finder
2. Paste your Python directory (without filename)
   - Example: `/opt/homebrew/bin/`
3. Drag `python3` file into Privacy settings

### Method 2: Use "+" Button
1. Click 🔒 lock icon (bottom-left of Privacy settings)
2. Enter password
3. Click "+" button
4. Navigate to your Python path
5. Select `python3` → Click "Open"

### Method 3: Add Terminal Instead
1. Navigate to `/Applications/Utilities/`
2. Select `Terminal.app`
3. Click "Open"

**Note:** Adding Terminal is easier but less secure

---

## ❌ Troubleshooting

### "This app cannot be opened"
**Try First Run:**
1. Run your script (will fail)
2. System Settings → Privacy & Security
3. Scroll down → Click "Open Anyway"

**Or Reset Permissions:**
```bash
tccutil reset ScreenCapture
tccutil reset Accessibility
tccutil reset Microphone
```

### Still Not Working?
✅ Restart Terminal **completely** (Cmd+Q)
✅ Check you added the **correct** Python path
✅ Verify checkboxes are **enabled**
✅ Try system restart

---

## 🚀 Quick Setup Commands

```bash
# 1. Navigate to directory
cd /path/to/mlx-vlm/computer_use

# 2. Install dependencies
pip install -r requirements.txt
pip install torchvision --index-url https://download.pytorch.org/whl/cpu

# 3. Run interactive setup
bash setup_permissions.sh

# 4. Verify permissions
python3 verify_permissions.py

# 5. Run the app
python3 autonomous_gui_agent.py
```

---

## 📱 One-Line System Settings Opener

```bash
# Open Privacy & Security directly
open "x-apple.systempreferences:com.apple.preference.security?Privacy"
```

---

## ✅ Success Checklist

- [ ] Found Python path with `which python3`
- [ ] Added to Screen Recording → Checkbox enabled
- [ ] Added to Accessibility → Checkbox enabled
- [ ] Added to Microphone (if using voice) → Checkbox enabled
- [ ] Restarted Terminal (Cmd+Q)
- [ ] Ran `verify_permissions.py` → All tests passed
- [ ] Installed all dependencies
- [ ] Installed torchvision

---

## 📖 Full Documentation

- **Detailed Guide:** [PERMISSIONS_GUIDE.md](PERMISSIONS_GUIDE.md)
- **Main README:** [README.md](README.md)
- **Torchvision Fix:** [TORCHVISION_FIX.md](TORCHVISION_FIX.md)

---

<p align="center">
  <b>Print this page for quick reference! 📋</b>
</p>
