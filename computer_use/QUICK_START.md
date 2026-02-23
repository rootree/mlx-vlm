# Quick Start Guide - Autonomous GUI Agent

## Run the Script
```bash
python3 /Users/churaiv/IdeaProjects/mlx-vlm/computer_use/autonomous_gui_agent.py
```

## How It Works
1. Script takes a screenshot of your screen
2. You give it a natural language command
3. AI figures out what to click/type
4. It performs the action automatically
5. Repeats until task is done

## Example Commands

### Simple Tasks
```
Open Safari
Open Calculator and compute 15 + 27
Open Notes and create a new note
```

### Web Browsing
```
Open Safari, navigate to google.com, and search for weather
Go to youtube.com and search for Python tutorials
```

### Multi-Step
```
Open Mail and compose a new email to john@example.com
Create a new folder called "Projects" on Desktop
Open Calendar and create an event for tomorrow at 2pm
```

## What the AI Can Do

| Action | Description | Example |
|--------|-------------|---------|
| **CLICK** | Click buttons, links, icons | "Click the Send button" |
| **INPUT** | Type text | "Type 'Hello World'" |
| **SCROLL** | Scroll page | "Scroll down" |
| **ENTER** | Press Enter key | "Press Enter" |
| **HOVER** | Hover over element | "Hover over the menu" |
| **COPY** | Copy text | "Copy the selected text" |
| **WAIT** | Wait 5 seconds | Automatic for page loads |
| **ANSWER** | Respond with info | "What's on screen?" |

## Tips

✅ **Be specific**: "Open Safari" instead of "Open browser"  
✅ **Natural language**: Just describe what you want  
✅ **One task at a time**: Build up complexity  
✅ **Wait for completion**: Let it finish before next command

## Special Commands

- Type `exit` to quit the program
- The AI will ask for help if it gets stuck (CALL_USER)

## Output Files

- **Screenshots**: `computer_use/screenshots/screenshot_*.png`
- **History**: `computer_use/navigation_history.csv`
- **Console**: Real-time action logs

## Visual Feedback

When the agent acts, you'll see:
- 🔴 Red circle showing where it's clicking
- 🖱️ Animated cursor movement
- 📝 Action label (CLICK, TYPE, etc.)

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Audio warnings | Safe to ignore, audio is optional |
| Agent stuck | Wait for CALL_USER or restart |
| Wrong action | Give clearer instructions |
| Exit script | Type `exit` at prompt |

## Example Session

```
What would you like me to do?: Open Calculator and compute 25 * 48

Planner: I need to open Calculator first
Action: CLICK on Calculator icon
✓ Executed

Planner: Now click number 2
Action: CLICK on "2" button
✓ Executed

[... continues ...]

Task completed successfully!

What would you like me to do?: exit
```

## First Time Setup

1. Grant **Screen Recording** permission
2. Grant **Accessibility** permission
3. Models download automatically (~8GB total)
4. Run the script and give it a task!

---

**That's it! Just describe what you want, and the AI does it.** 🎯
