# 🤖 Autonomous GUI Agent - Documentation Index

## What Is This?

An AI-powered assistant that controls your computer's GUI using natural language commands. Just tell it what to do, and it figures out what to click, type, and interact with automatically.

---

## 🚀 Quick Start

### Run the Script
```bash
python3 /Users/churaiv/IdeaProjects/mlx-vlm/computer_use/autonomous_gui_agent.py
```

### Try Your First Command
```
Open Calculator and compute 25 * 48
```

That's it! The AI handles everything else.

---

## 📚 Documentation

Choose your reading style:

### 🏃 **I Want to Start NOW** (2 minutes)
→ Read [QUICK_START.md](QUICK_START.md)
- How to run
- Example commands
- Basic troubleshooting

### 📖 **I Want the Full Guide** (15 minutes)
→ Read [USER_GUIDE.md](USER_GUIDE.md)
- Complete walkthrough
- How it works
- All features explained
- Advanced usage

### 💡 **I Just Want Examples** (5 minutes)
→ Read [COMMAND_EXAMPLES.md](COMMAND_EXAMPLES.md)
- 100+ example commands
- Organized by category
- Copy-paste ready

### 🔧 **Technical Details** (Developers)
→ Read [COORDINATE_FIX_SUMMARY.md](COORDINATE_FIX_SUMMARY.md)
- Bug fixes implemented
- Architecture details
- Testing information

### 🆘 **Something Broke**
→ Read [QUICK_FIX_GUIDE.md](QUICK_FIX_GUIDE.md)
- Common issues
- Solutions applied
- Verification steps

---

## 💬 What Commands Does It Accept?

### Short Answer
**Any natural language description!** Examples:
```
Open Safari
Open Safari and go to google.com
Open Safari, navigate to google.com, and search for weather
```

### The AI Understands:
- ✅ Simple commands: `Open Calculator`
- ✅ Multi-step tasks: `Open Safari and go to google.com`
- ✅ Complex workflows: `Search YouTube for tutorials and play the first video`
- ✅ Information requests: `What is on the screen?`

**No special syntax needed - just plain English!**

---

## 🎯 Quick Examples

### Web Browsing
```
Open Safari and navigate to google.com
Search for Python tutorials on YouTube
Go to reddit.com and search for machine learning
```

### Productivity
```
Open Calculator and compute 123 + 456
Create a new note saying "Meeting at 3pm"
Open Mail and compose email to john@example.com
```

### File Management
```
Open Finder and navigate to Documents
Create a new folder called "Projects" on Desktop
```

### System Information
```
What is the battery percentage?
What applications are currently open?
```

---

## 🎬 Example Session

```bash
$ python3 autonomous_gui_agent.py

Screen Navigation Assistant
Type 'exit' to quit

What would you like me to do?: Open Calculator and compute 25 * 48

Planner: Opening Calculator...
✓ CLICK on Calculator icon

Planner: Clicking 2...
✓ CLICK on "2" button

[... continues automatically ...]

Result: 1200

Task completed successfully!

What would you like me to do?: exit
```

---

## 🛠️ How It Works

```
You → Natural Language Command
  ↓
AI → Takes Screenshot
  ↓
AI → Plans Actions
  ↓
AI → Finds UI Elements
  ↓
AI → Executes Actions (Click, Type, etc.)
  ↓
AI → Repeats Until Complete
  ↓
✅ Done!
```

---

## 📦 What Gets Created

### Every Run Creates:
1. **Screenshots** → `screenshots/screenshot_*.png`
2. **History** → `navigation_history.csv`
3. **Console Logs** → Real-time action output

---

## ⚙️ Requirements

- macOS (Apple Silicon recommended)
- Python 3.14+
- Screen Recording permissions
- Accessibility permissions
- ~8GB for models (downloads automatically first run)

---

## 🎓 Learning Path

1. **Start Simple**: `Open Calculator`
2. **Add Steps**: `Open Calculator and compute 15 + 27`
3. **Go Complex**: `Open Safari, go to google.com, and search for weather`
4. **Get Creative**: Multi-app workflows!

---

## 💡 Pro Tips

✅ **Be Specific**: Use app names (Safari, not browser)  
✅ **Chain Actions**: Combine multiple steps  
✅ **Natural Language**: Talk like to a person  
✅ **Wait for Completion**: Let it finish before new command

---

## 🆘 Help & Troubleshooting

### Common Issues

| Issue | Solution |
|-------|----------|
| Audio warnings | Safe to ignore - audio is optional |
| AI gets stuck | It will ask for help (CALL_USER) |
| Wrong action | Be more specific in command |
| Exit script | Type `exit` at any prompt |

### Get More Help
- Check [USER_GUIDE.md](USER_GUIDE.md) for detailed troubleshooting
- Review [COMMAND_EXAMPLES.md](COMMAND_EXAMPLES.md) for better phrasing

---

## 🧪 Test Files

Want to verify everything works?

```bash
# Test coordinate handling
python3 test_coordinate_fix.py

# Test path resolution  
python3 test_path_resolution.py
```

---

## 📝 File Structure

```
computer_use/
├── autonomous_gui_agent.py    # Main script
├── utils.py                    # Helper functions
├── audio/                      # Audio feedback files
│   ├── ask.wav
│   ├── ok.wav
│   └── task_completed.wav
├── screenshots/                # Auto-generated screenshots
├── navigation_history.csv      # Action history log
│
├── README_GUIDE.md            # ← You are here
├── USER_GUIDE.md              # Complete guide
├── QUICK_START.md             # Fast intro
├── COMMAND_EXAMPLES.md        # Command library
├── COORDINATE_FIX_SUMMARY.md  # Technical details
└── QUICK_FIX_GUIDE.md         # Bug fixes
```

---

## 🎯 Start Now!

1. **Run the script:**
   ```bash
   python3 autonomous_gui_agent.py
   ```

2. **Give it a command:**
   ```
   Open Calculator and compute 15 + 27
   ```

3. **Watch the magic happen!** ✨

---

## 📖 Documentation Quick Links

- 🏃 [QUICK_START.md](QUICK_START.md) - Start in 2 minutes
- 📖 [USER_GUIDE.md](USER_GUIDE.md) - Complete manual
- 💡 [COMMAND_EXAMPLES.md](COMMAND_EXAMPLES.md) - 100+ examples
- 🔧 [COORDINATE_FIX_SUMMARY.md](COORDINATE_FIX_SUMMARY.md) - Technical docs
- 🆘 [QUICK_FIX_GUIDE.md](QUICK_FIX_GUIDE.md) - Troubleshooting

---

**Questions? Check USER_GUIDE.md for everything you need to know!** 📚

**Ready to automate? Just run the script and describe what you want!** 🚀
