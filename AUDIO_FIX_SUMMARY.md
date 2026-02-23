# Audio Parameter Fix Summary

## Problem

The MLX-VLM server was raising an error when using models that don't support audio (like Qwen2.5-VL):

```
ValueError: Failed to process inputs with error: Processor Qwen2_5_VLProcessor ... does not support audio parameter
```

## Root Cause

1. The server initializes `audio = []` (empty list) for all requests
2. Even when no audio is provided, the empty list `[]` is passed to the `generate()` function
3. The `process_inputs()` function in `utils.py` was checking `if audio is not None:`
4. Since an empty list `[]` is not `None`, the condition was `True`
5. The code tried to add the `audio` parameter to processors that don't support it (like Qwen2.5-VL)
6. This caused the error for all requests to non-audio models, even when no audio was being used

## Solution

Updated two places in `/Users/churaiv/IdeaProjects/mlx-vlm/mlx_vlm/utils.py`:

### 1. In `process_inputs()` function (line ~834)

**Before:**
```python
if audio is not None:
    if "audio" in parameters:
        args["audio"] = audio
    else:
        raise ValueError(f"Processor {processor} does not support audio parameter")
```

**After:**
```python
if audio is not None and len(audio) > 0:
    if "audio" in parameters:
        args["audio"] = audio
    else:
        raise ValueError(f"Processor {processor} does not support audio parameter")
```

### 2. In `prepare_inputs()` function (line ~988)

**Before:**
```python
if audio is not None:
    if not isinstance(audio, list):
        audio = [audio]
```

**After:**
```python
if audio is not None and len(audio) > 0:
    if not isinstance(audio, list):
        audio = [audio]
```

## Impact

- ✅ Requests to models without audio support (like Qwen2.5-VL) now work correctly
- ✅ Requests with empty audio lists are handled gracefully
- ✅ Requests with actual audio files to audio-capable models (like Gemma-3n) still work
- ✅ No breaking changes to the API

## Testing

Created `test_audio_fix.py` to verify the fix handles all scenarios:
- ✅ Non-audio processors with empty audio list (main fix)
- ✅ Non-audio processors with None audio
- ✅ Audio-capable processors with audio files
- ✅ Audio-capable processors with empty audio list

All tests pass successfully.
