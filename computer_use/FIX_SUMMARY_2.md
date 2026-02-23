# GUI Agent Fix Summary

## Issues Fixed

### 1. Incorrect Function Call Signature (gui_agent.py)
**Problem:** The `load()` function was being called with a dictionary as the second positional argument, which was interpreted as `adapter_path` parameter and caused a TypeError when trying to convert it to a Path object.

**Original Code:**
```python
model, processor = load(
    "mlx-community/ShowUI-2B-bf16",
    {"min_pixels": min_pixels, "max_pixels": max_pixels},
)
```

**Fixed Code:**
```python
model, processor = load(
    "mlx-community/ShowUI-2B-bf16",
    min_pixels=min_pixels,
    max_pixels=max_pixels,
)
```

**File Changed:** `/Users/churaiv/IdeaProjects/mlx-vlm/computer_use/gui_agent.py` (line 220-224)

### 2. Missing Torchvision Dependency
**Problem:** The ShowUI-2B model uses Qwen2VLProcessor which includes video processing components that require torchvision. When torchvision is not installed, the AutoProcessor fails to load.

**Solution:** 
1. Added graceful error handling in `mlx_vlm/utils.py` to provide clear error messages when torchvision is missing
2. Installed torchvision package: `pip install torchvision`

**File Changed:** `/Users/churaiv/IdeaProjects/mlx-vlm/mlx_vlm/utils.py` (load_processor function)

## How to Test

Run the gui_agent.py script:
```bash
cd /Users/churaiv/IdeaProjects/mlx-vlm/computer_use
python3 gui_agent.py
```

The script should now:
1. Successfully load the ShowUI-2B-bf16 model
2. Initialize the processor with the correct min_pixels and max_pixels parameters
3. Start the interactive screen navigation assistant

## Dependencies Required

- torchvision (for video processor components)
- All existing mlx-vlm requirements

## Future Improvements

Consider adding torchvision to the requirements.txt or making it an optional dependency with clear documentation about when it's needed.
