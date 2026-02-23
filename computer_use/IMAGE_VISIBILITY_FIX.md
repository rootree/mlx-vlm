# Image Visibility Fix for Qwen2.5-VL

## Problem Summary

When analyzing long screenshots (e.g., full webpage captures), the LLM was giving incorrect coordinate estimates. For example, it reported the "Add to Cart" button at 80% from the top, when it should have been around 30%.

## Root Cause

The Qwen2.5-VL processor automatically resizes images to fit within `min_pixels` and `max_pixels` constraints using a `smart_resize` function. The default `MAX_PIXELS` was set to `1280 * 28 * 28 = 1,003,520 pixels`.

For a tall screenshot (e.g., 2133x8970 pixels), the processing pipeline was:

1. **User's downscaling**: 2133x8970 → 799x3360 (2,684,640 pixels)
2. **Processor's automatic resize**: 799x3360 → 476x2044 (972,944 pixels) to fit MAX_PIXELS

The second resize was **only 61% of the downscaled image**, causing significant loss of detail, especially at the bottom of long pages.

## Solution

### 1. Increase MAX_PIXELS Limit

Increase `MAX_PIXELS` from `1280 * 28 * 28` to `3200 * 28 * 28` (2,508,800 pixels):

```python
MIN_PIXELS = 256 * 28 * 28  # ~200K pixels
MAX_PIXELS = 3200 * 28 * 28  # ~2.5M pixels (increased from 1280*28*28)
```

### 2. Override Processor Settings

After loading the model, override the processor's pixel limits:

```python
# Load model
model, processor = load(model_path)

# Override processor limits
if hasattr(processor, 'image_processor'):
    if hasattr(processor.image_processor, 'max_pixels'):
        processor.image_processor.max_pixels = MAX_PIXELS
    if hasattr(processor.image_processor, 'min_pixels'):
        processor.image_processor.min_pixels = MIN_PIXELS
```

### 3. Adjust Downscaling Strategy

Update the pre-downscaling to produce larger images that work well with the new limits:

```python
MAX_SCREENSHOT_SIDE = 2800  # Increased to allow taller images
MIN_SCREENSHOT_WIDTH = 900  # Ensure text remains readable
```

## Results

### Before Fix
- Original: 2133x8970
- Downscaled: 799x3360  
- **Processor resized to: 476x2044 (61% of downscaled, 35% of original)**
- Model response: "Add to Cart button at 80%" ❌

### After Fix
- Original: 2133x8970
- Downscaled: 900x3784
- **Processor resized to: 756x3220 (86% of downscaled, 36% of original width)**
- Model response: "Add to Cart button at 30%" ✅

## How to Verify Image Processing

Add diagnostics to check what the model actually sees:

```python
# Calculate what processor will do
import math

def round_by_factor(num, factor):
    return round(num / factor) * factor

def floor_by_factor(num, factor):
    return int(num / factor) * factor

w, h = downscaled_img.size
h_bar = max(IMAGE_FACTOR, round_by_factor(h, IMAGE_FACTOR))
w_bar = max(IMAGE_FACTOR, round_by_factor(w, IMAGE_FACTOR))

if h_bar * w_bar > MAX_PIXELS:
    beta = math.sqrt((h * w) / MAX_PIXELS)
    h_bar = floor_by_factor(h / beta, IMAGE_FACTOR)
    w_bar = floor_by_factor(w / beta, IMAGE_FACTOR)
    print(f"Image will be resized to: {w_bar}x{h_bar} = {w_bar * h_bar:,} pixels")
    print(f"This is {(1/beta)*100:.1f}% of your downscaled image")
```

## Memory Considerations

- **1280 * 28 * 28 = 1,003,520 pixels** → Peak memory: ~13-15 GB
- **3200 * 28 * 28 = 2,508,800 pixels** → Peak memory: ~13-15 GB (similar)

The increased MAX_PIXELS does not significantly increase memory usage because the model processes patches efficiently. The actual memory is determined more by the model size (7B-4bit) than the image dimensions.

## Key Takeaway

**When the LLM gives incorrect spatial coordinates, check if the image is being automatically resized by the processor.** The default limits may be too restrictive for tall screenshots. Increasing MAX_PIXELS allows the model to see more of the image content without excessive downscaling.
