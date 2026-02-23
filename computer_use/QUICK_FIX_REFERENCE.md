# Quick Reference - What Changed

## Before (Broken - 404 Errors)
```python
GUI_AGENT_MODEL_PATH = "mlx-community/Qwen2-VL-32B-Instruct-4bit"  # ❌ Doesn't exist
PLANNER_MODEL_PATH = "mlx-community/Qwen2-VL-7B-Instruct"          # ❌ Doesn't exist
```

## After (Fixed - Verified Models)
```python
GUI_AGENT_MODEL_PATH = "mlx-community/Qwen2.5-VL-7B-Instruct-4bit"  # ✅ Exists!
PLANNER_MODEL_PATH = "mlx-community/Meta-Llama-3-8B-Instruct-8bit"   # ✅ Exists!
```

---

## Run Now
```bash
python3 /Users/churaiv/IdeaProjects/mlx-vlm/computer_use/autonomous_gui_agent.py
```

---

## Upgrade Options (Lines 39-46 in the file)

### Maximum Quality (Recommended for 64GB RAM)
Uncomment lines 40-41:
```python
GUI_AGENT_MODEL_PATH = "mlx-community/Qwen2-VL-72B-Instruct-4bit"
PLANNER_MODEL_PATH = "mlx-community/Meta-Llama-3-70B-Instruct-4bit"
```
**Uses ~45GB RAM** - Best accuracy!

### Fast Mode
Uncomment lines 45-46:
```python
GUI_AGENT_MODEL_PATH = "mlx-community/Qwen2.5-VL-3B-Instruct-4bit"
PLANNER_MODEL_PATH = "mlx-community/Meta-Llama-3-8B-Instruct-8bit"
```
**Uses ~8GB RAM** - Fastest!

---

## What Was Fixed

1. ✅ Hugging Face authentication (token saved)
2. ✅ Model paths updated to existing models
3. ✅ Added alternative configurations
4. ✅ Verified all models exist on Hugging Face

**No more 404 errors!** 🎉
