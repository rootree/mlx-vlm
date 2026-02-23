# Image Visibility and max_pixels Configuration Guide

## Problem: Model Can't See Full Image Content

When you see incorrect position descriptions like "The 'Add to Cart' button is located around 80% down from the top of the image" when it's actually elsewhere, this is usually because:

1. **The image is being downscaled** to fit within the `max_pixels` limit
2. **Long/tall images lose detail** when resized to meet pixel constraints
3. **The model sees a compressed version** of your image, not the full resolution

## How max_pixels Works

Vision Language Models (VLMs) have limits on image size:

- `min_pixels`: Minimum number of pixels (default: 3136)
- `max_pixels`: Maximum number of pixels (default: 12,845,056 ≈ 12.8 megapixels)

For a **long webpage screenshot** (e.g., 1400×5000 pixels = 7 million pixels):
- ✅ Fits within 12.8MP limit
- ✅ No resizing needed

For a **very long screenshot** (e.g., 1400×10000 pixels = 14 million pixels):
- ❌ Exceeds 12.8MP limit
- ⚠️ Image gets downscaled to ~1240×8860 pixels
- ⚠️ Details are lost, positions may be misinterpreted

## Solution 1: Increase max_pixels (Programmatically)

### For Python Scripts

```python
import mlx.core as mx
from mlx_vlm import load, generate
from mlx_vlm.prompt_utils import apply_chat_template
from mlx_vlm.utils import load_config
from PIL import Image

# Load the model
model_path = "mlx-community/Qwen2.5-VL-7B-Instruct-4bit"
model, processor = load(model_path)
config = load_config(model_path)

# IMPORTANT: Increase max_pixels to handle larger images
# Note: Higher values use more memory!
MAX_PIXELS = 28 * 28 * 3200  # ~2.5 megapixels (conservative)
# MAX_PIXELS = 28 * 28 * 6400  # ~5 megapixels (moderate)
# MAX_PIXELS = 28 * 28 * 12800 # ~10 megapixels (high memory)
# MAX_PIXELS = 28 * 28 * 25600 # ~20 megapixels (very high memory)

# Apply the new limits
if hasattr(processor, 'image_processor'):
    if hasattr(processor.image_processor, 'max_pixels'):
        processor.image_processor.max_pixels = MAX_PIXELS
        print(f"✓ Updated max_pixels to {MAX_PIXELS:,}")

# Now generate with your long image
image = ["path/to/your/long_screenshot.png"]
prompt = "Where is the 'Add to Cart' button located?"

formatted_prompt = apply_chat_template(
    processor, config, prompt, num_images=len(image)
)

output = generate(model, processor, formatted_prompt, image, verbose=True)
print(output)
```

### For Server/API Usage

Currently, the server doesn't expose `max_pixels` as a parameter. You need to modify the server code:

**File: `/Users/churaiv/IdeaProjects/mlx-vlm/mlx_vlm/server.py`**

Add after model loading (around line 815):

```python
# Get model, processor, config - loading if necessary
model, processor, config = get_cached_model(request.model, request.adapter_path)

# Increase max_pixels for long images
if hasattr(processor, 'image_processor') and hasattr(processor.image_processor, 'max_pixels'):
    # Use a higher limit for long screenshots
    processor.image_processor.max_pixels = 28 * 28 * 12800  # ~10 megapixels
    print(f"✓ Server max_pixels: {processor.image_processor.max_pixels:,}")
```

## Solution 2: Pre-process Your Images

If you can't increase `max_pixels` (memory constraints), pre-process your images:

```python
from PIL import Image

def smart_resize_long_image(image_path, max_height=8000, target_width=1400):
    """
    Resize very long images while maintaining readability
    """
    img = Image.open(image_path)
    width, height = img.size
    
    # If image is too tall, resize it
    if height > max_height:
        aspect_ratio = width / height
        new_height = max_height
        new_width = int(new_height * aspect_ratio)
        img = img.resize((new_width, new_height), Image.Resampling.LANCZOS)
        print(f"Resized from {width}×{height} to {new_width}×{new_height}")
    
    return img

# Use it
resized_img = smart_resize_long_image("screenshot.png")
resized_img.save("screenshot_resized.png")
```

## Solution 3: Split Long Images

For extremely long images, split them into sections:

```python
def split_long_image(image_path, section_height=4000, overlap=200):
    """
    Split a long image into overlapping sections
    """
    img = Image.open(image_path)
    width, height = img.size
    
    sections = []
    y = 0
    section_num = 0
    
    while y < height:
        # Calculate section bounds
        y_end = min(y + section_height, height)
        
        # Crop section
        section = img.crop((0, y, width, y_end))
        section_path = f"section_{section_num}.png"
        section.save(section_path)
        sections.append(section_path)
        
        # Move to next section with overlap
        y += section_height - overlap
        section_num += 1
    
    return sections

# Then ask about specific sections
sections = split_long_image("long_screenshot.png")
# Query each section separately
```

## How to Check Current Settings

```python
from mlx_vlm import load

model_path = "mlx-community/Qwen2.5-VL-7B-Instruct-4bit"
model, processor = load(model_path)

if hasattr(processor, 'image_processor'):
    proc = processor.image_processor
    if hasattr(proc, 'max_pixels'):
        print(f"Current max_pixels: {proc.max_pixels:,}")
        print(f"Current min_pixels: {proc.min_pixels:,}")
        
        # Calculate what this means for image dimensions
        import math
        max_side = int(math.sqrt(proc.max_pixels))
        print(f"Approximate max dimensions: {max_side}×{max_side}")
    else:
        print("Processor doesn't have max_pixels attribute")
```

## Memory Considerations

| max_pixels | Approx Max Dimensions | Memory Usage | Recommendation |
|------------|----------------------|--------------|----------------|
| 2.5M | 1580×1580 | Low | Very tall images will be heavily compressed |
| 5M | 2236×2236 | Medium | Good for most screenshots |
| 10M | 3162×3162 | High | Good for long screenshots |
| 20M | 4472×4472 | Very High | Only if you have enough RAM |

## Recommended Configuration for Long Screenshots

For analyzing long webpage screenshots:

```python
# Conservative (works on most Macs with 16GB+ RAM)
processor.image_processor.max_pixels = 28 * 28 * 6400  # ~5 megapixels

# Aggressive (needs 32GB+ RAM)
processor.image_processor.max_pixels = 28 * 28 * 12800  # ~10 megapixels
```

## Testing Your Configuration

```python
from PIL import Image

# Load your image
img = Image.open("your_long_screenshot.png")
width, height = img.size
total_pixels = width * height

print(f"Image size: {width}×{height}")
print(f"Total pixels: {total_pixels:,}")
print(f"max_pixels: {processor.image_processor.max_pixels:,}")

if total_pixels > processor.image_processor.max_pixels:
    # Calculate resize ratio
    ratio = (processor.image_processor.max_pixels / total_pixels) ** 0.5
    new_width = int(width * ratio)
    new_height = int(height * ratio)
    print(f"⚠️  Image will be resized to: {new_width}×{new_height}")
    print(f"   Detail loss: {(1-ratio)*100:.1f}%")
else:
    print(f"✅ Image fits within max_pixels, no resizing needed")
```

## Summary

The "80% down from top" error you're seeing is likely because:

1. Your image is very long (tall)
2. It exceeds the default `max_pixels` limit
3. The model sees a downscaled version
4. Positions are misinterpreted in the compressed image

**Quick fix**: Increase `max_pixels` before calling generate:

```python
processor.image_processor.max_pixels = 28 * 28 * 12800  # 10MP
```

**Watch out for**: Memory usage increases with higher `max_pixels`!
