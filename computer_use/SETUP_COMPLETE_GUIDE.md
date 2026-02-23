# Complete Setup Guide for MLX-VLM Computer Use

This document provides a comprehensive overview of all setup steps, troubleshooting, and resources.

---

## 📚 Documentation Index

1. **[README.md](README.md)** - Main project documentation
2. **[PERMISSIONS_GUIDE.md](PERMISSIONS_GUIDE.md)** - Detailed step-by-step permission setup
3. **[PERMISSIONS_QUICKREF.md](PERMISSIONS_QUICKREF.md)** - Quick reference card (print-friendly)
4. **[TORCHVISION_FIX.md](TORCHVISION_FIX.md)** - Fix for torchvision ImportError

---

## 🎯 What You Need to Know

### Your Questions Answered:

#### Q: What do I need to do for Screen Recording permission?
**A:** You need to add your Python executable (or Terminal app) to macOS Screen Recording permissions:

1. Open **System Settings** → **Privacy & Security** → **Screen Recording**
2. Click the 🔒 lock icon and enter your password
3. Click the **"+"** button
4. Add your Python executable or Terminal app
5. **Enable the checkbox** next to it
6. **Restart Terminal completely** (Cmd+Q)

#### Q: What do I need to do for System Audio Recording (Microphone)?
**A:** Similar process for voice control features:

1. Open **System Settings** → **Privacy & Security** → **Microphone**
2. Click the 🔒 lock icon and enter your password
3. Click the **"+"** button
4. Add your Python executable or Terminal app
5. **Enable the checkbox** next to it
6. **Restart Terminal completely** (Cmd+Q)

#### Q: macOS doesn't allow me to add custom applications. How to fix?
**A:** There are several solutions:

**Solution 1: Find Python Path First**
```bash
# Run this to find your Python
which python3
# Copy the output, e.g., /opt/homebrew/bin/python3
```

Then in Finder:
- Press `Cmd + Shift + G`
- Paste the directory (remove filename): `/opt/homebrew/bin/`
- Drag the `python3` file into Privacy settings

**Solution 2: Unlock System Settings**
- Click the 🔒 lock icon at bottom-left
- Enter your password
- The "+" button should now work

**Solution 3: "Open Anyway" Method**
1. Try running your script once (it will fail)
2. Open System Settings → Privacy & Security
3. Scroll to bottom - you'll see "python3 was blocked"
4. Click **"Open Anyway"**

**Solution 4: Reset Permissions**
```bash
tccutil reset ScreenCapture
tccutil reset Accessibility
tccutil reset Microphone
```
Then re-add permissions through System Settings

**Solution 5: Use Terminal Instead**
- Add `/Applications/Utilities/Terminal.app` instead of Python
- This is easier but gives broader permissions

---

## 🚀 Quickest Way to Get Started

### Option 1: Interactive Setup (Recommended)
```bash
cd /path/to/mlx-vlm/computer_use
bash setup_permissions.sh
```

This script will:
- Detect your Python path
- Show you exactly what to add
- Offer to open System Settings
- Test your permissions
- Guide you through fixes

### Option 2: Manual Setup
```bash
# 1. Find Python path
which python3

# 2. Install dependencies
pip install -r requirements.txt
pip install torchvision --index-url https://download.pytorch.org/whl/cpu

# 3. Add Python to these locations in System Settings:
#    - Privacy & Security → Screen Recording
#    - Privacy & Security → Accessibility
#    - Privacy & Security → Microphone (for voice control)

# 4. Restart Terminal (Cmd+Q)

# 5. Verify
python3 verify_permissions.py

# 6. Run
python3 autonomous_gui_agent.py
```

---

## 🔍 Step-by-Step Visual Guide

### Finding Your Python Executable

```
Terminal Command:
┌─────────────────────────────────────┐
│ $ which python3                     │
│ /opt/homebrew/bin/python3          │
└─────────────────────────────────────┘
```

### Adding to System Settings

```
System Settings Navigation:
┌─────────────────────────────────────┐
│ 🍎 System Settings                  │
│   └─ Privacy & Security             │
│      ├─ Screen Recording ← Add here │
│      ├─ Accessibility    ← Add here │
│      └─ Microphone       ← Add here │
└─────────────────────────────────────┘
```

### Using Cmd+Shift+G in Finder

```
1. Open Finder
2. Press: Cmd + Shift + G
┌─────────────────────────────────────┐
│ Go to the folder:                   │
│ /opt/homebrew/bin/          [Go]    │
└─────────────────────────────────────┘
3. Find 'python3' file
4. Drag to System Settings
```

---

## 🧪 Testing Your Setup

### Quick Test
```bash
cd computer_use
python3 verify_permissions.py
```

### Manual Tests

**Screen Recording:**
```bash
python3 -c "from PIL import ImageGrab; img = ImageGrab.grab(); print(f'✓ Works! Size: {img.size}')"
```

**Accessibility:**
```bash
python3 -c "import pyautogui; pos = pyautogui.position(); print(f'✓ Works! Mouse at: {pos}')"
```

**Microphone:**
```bash
python3 -c "import sounddevice as sd; devices = sd.query_devices(); print(f'✓ Works! Found {len(devices)} devices')"
```

---

## ❌ Common Problems & Solutions

### Problem: "Operation not permitted"
**Cause:** Missing permissions
**Fix:** 
1. Add Python to all 3 permissions
2. Restart Terminal (Cmd+Q)
3. Verify with `verify_permissions.py`

### Problem: "ImportError: AutoVideoProcessor requires Torchvision"
**Cause:** Missing torchvision library
**Fix:**
```bash
pip install torchvision --index-url https://download.pytorch.org/whl/cpu
```

### Problem: "ModuleNotFoundError: No module named '_tkinter'"
**Cause:** Missing tkinter
**Fix:** Don't worry! The app works without it. Visual overlays disabled.
**Optional Install:**
```bash
brew install python-tk@3.14
```

### Problem: "This app cannot be opened"
**Cause:** macOS Gatekeeper blocking Python
**Fix:** Run script once, then System Settings → "Open Anyway"

### Problem: Permissions set but still failing
**Cause:** Terminal not restarted
**Fix:** 
1. Quit Terminal completely (Cmd+Q)
2. Re-open Terminal
3. Try again

---

## 📖 Which Documentation Should I Read?

**Just want to get started quickly?**
→ Use the **Interactive Setup Script**: `bash setup_permissions.sh`

**Need step-by-step instructions with explanations?**
→ Read **[PERMISSIONS_GUIDE.md](PERMISSIONS_GUIDE.md)**

**Want a printable reference?**
→ Use **[PERMISSIONS_QUICKREF.md](PERMISSIONS_QUICKREF.md)**

**Having torchvision errors?**
→ Check **[TORCHVISION_FIX.md](TORCHVISION_FIX.md)**

**Want to understand the whole project?**
→ Read the main **[README.md](README.md)**

---

## 🎓 Understanding macOS Permissions

### Why do we need these permissions?

**Screen Recording:**
- The AI needs to see your screen
- Without it: Can't capture screenshots
- Used: Every time the AI analyzes your screen

**Accessibility:**
- The AI needs to control mouse and keyboard
- Without it: Can't click, type, or move cursor
- Used: When executing automated actions

**Microphone:**
- For voice commands (optional)
- Without it: Voice control won't work
- Used: Only in `autonomous_gui_agent_voice.py`

### Why is it hard to add custom applications?

macOS Gatekeeper protects users by:
- Only allowing verified apps by default
- Requiring explicit permission for scripts
- Blocking unsigned executables

This is GOOD for security! Our workarounds:
1. Manually approve Python executable
2. Add Terminal app (broader permissions)
3. Use `tccutil` to reset and re-grant
4. "Open Anyway" after first blocked attempt

---

## 💡 Pro Tips

1. **Virtual Environments**: Always add the venv Python, not system Python
   ```bash
   source venv/bin/activate
   which python3  # Use THIS path
   ```

2. **Copy Path to Clipboard**: 
   ```bash
   which python3 | pbcopy
   ```

3. **Open System Settings Directly**:
   ```bash
   open "x-apple.systempreferences:com.apple.preference.security?Privacy"
   ```

4. **Test Individual Permissions**: Use the test commands in verify_permissions.py

5. **Keep This Open**: Have PERMISSIONS_QUICKREF.md open while setting up

---

## 🆘 Still Need Help?

1. **Run the verification script**: `python3 verify_permissions.py`
2. **Check the detailed guide**: [PERMISSIONS_GUIDE.md](PERMISSIONS_GUIDE.md)
3. **Use the interactive setup**: `bash setup_permissions.sh`
4. **Check macOS Console**: Look for permission errors
5. **Create an issue**: Include output of verification script

---

## ✅ Final Checklist

Before running the app, confirm:

- [ ] Python path found: `which python3`
- [ ] Dependencies installed: `pip install -r requirements.txt`
- [ ] Torchvision installed: `pip install torchvision --index-url https://download.pytorch.org/whl/cpu`
- [ ] Screen Recording: Python added + checkbox enabled
- [ ] Accessibility: Python added + checkbox enabled
- [ ] Microphone: Python added + checkbox enabled (if using voice)
- [ ] Terminal restarted: Cmd+Q and re-opened
- [ ] Verification passed: `python3 verify_permissions.py` shows all ✓
- [ ] Ready to run: `python3 autonomous_gui_agent.py`

---

<p align="center">
  <b>You're all set! 🎉</b><br>
  <i>Start automating your Mac with AI!</i>
</p>
