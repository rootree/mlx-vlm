"""
Example: How to increase max_pixels for long images in server mode

This patch shows how to modify the server to handle longer images.
Apply this to mlx_vlm/server.py to allow processing of very long screenshots.
"""

# Location: mlx_vlm/server.py
# Add this after line ~815 where the model is loaded in chat_completions_endpoint

def increase_max_pixels_for_long_images(processor, max_pixels=None):
    """
    Increase the max_pixels limit to handle longer images.

    Args:
        processor: The model processor
        max_pixels: New max_pixels value. If None, uses a sensible default.
                   Default is ~10 megapixels (good for long screenshots)
    """
    if max_pixels is None:
        # Default to 10 megapixels (good balance of quality and memory)
        # For Qwen models, use multiples of 28*28 for efficiency
        max_pixels = 28 * 28 * 12800  # ~10,035,200 pixels

    if hasattr(processor, 'image_processor'):
        if hasattr(processor.image_processor, 'max_pixels'):
            original_max = processor.image_processor.max_pixels
            processor.image_processor.max_pixels = max_pixels
            print(f"📸 Increased max_pixels: {original_max:,} → {max_pixels:,}")

            # Also adjust min_pixels if needed
            if hasattr(processor.image_processor, 'min_pixels'):
                min_pixels = 28 * 28 * 4  # ~3,136 pixels
                processor.image_processor.min_pixels = min_pixels
                print(f"📸 Set min_pixels: {min_pixels:,}")

            return True
    return False


# OPTION 1: Apply to ALL requests (add after model loading)
# File: mlx_vlm/server.py, around line 815

# Before (around line 815):
# model, processor, config = get_cached_model(request.model, request.adapter_path)

# After:
"""
model, processor, config = get_cached_model(request.model, request.adapter_path)

# Increase max_pixels for long images
increase_max_pixels_for_long_images(processor, max_pixels=28 * 28 * 12800)  # 10MP
"""


# OPTION 2: Make it configurable via request parameters
# Modify the ChatRequest class to add max_pixels parameter

# File: mlx_vlm/server.py, around line 120 (in ChatRequest class)

# Add this field:
"""
class ChatRequest(BaseModel):
    # ...existing fields...
    max_pixels: Optional[int] = None  # Allow users to specify max_pixels
"""

# Then in chat_completions_endpoint (around line 815):
"""
model, processor, config = get_cached_model(request.model, request.adapter_path)

# Apply custom max_pixels if provided
if request.max_pixels is not None:
    increase_max_pixels_for_long_images(processor, max_pixels=request.max_pixels)
else:
    # Use default increased limit for better image quality
    increase_max_pixels_for_long_images(processor)
"""


# OPTION 3: Auto-detect and adjust based on image size
# This is more complex but provides the best user experience

def auto_adjust_max_pixels(processor, images):
    """
    Automatically adjust max_pixels based on the largest image in the request.

    Args:
        processor: The model processor
        images: List of image paths or URLs
    """
    from PIL import Image
    import requests
    from io import BytesIO

    if not images:
        return

    max_image_pixels = 0

    for img_path in images:
        try:
            # Load image to check size
            if img_path.startswith(('http://', 'https://')):
                response = requests.get(img_path, timeout=10)
                img = Image.open(BytesIO(response.content))
            else:
                img = Image.open(img_path)

            width, height = img.size
            pixels = width * height
            max_image_pixels = max(max_image_pixels, pixels)

        except Exception as e:
            print(f"⚠️  Could not check image size for {img_path}: {e}")
            continue

    if max_image_pixels > 0:
        # Set max_pixels to accommodate the largest image
        # Add 10% buffer and round up to 28*28 blocks
        import math
        required_pixels = int(max_image_pixels * 1.1)
        blocks = math.ceil(math.sqrt(required_pixels) / 28)
        suggested_max_pixels = (blocks * 28) ** 2

        # Cap at 20MP to prevent OOM
        suggested_max_pixels = min(suggested_max_pixels, 28 * 28 * 25600)  # 20MP max

        if hasattr(processor, 'image_processor') and hasattr(processor.image_processor, 'max_pixels'):
            original = processor.image_processor.max_pixels
            if suggested_max_pixels > original:
                processor.image_processor.max_pixels = suggested_max_pixels
                print(f"📸 Auto-adjusted max_pixels: {original:,} → {suggested_max_pixels:,}")
                print(f"   (to accommodate {max_image_pixels:,} pixel image)")


# Use it in chat_completions_endpoint:
"""
# After extracting images from request (around line 840)
images = []
for content in chat_messages[-1].content:
    if isinstance(content, dict):
        if content["type"] == "input_image":
            images.append(content["image_url"])
        if content["type"] == "image_url":
            images.append(content["image_url"]["url"])

# Auto-adjust max_pixels based on image sizes
auto_adjust_max_pixels(processor, images)

# Continue with rest of the code...
"""


# TESTING THE CHANGES
# After applying any of the above options, test with curl:

"""
# Test with a long screenshot
curl -X POST "http://localhost:8080/chat/completions" \\
  -H "Content-Type: application/json" \\
  -d '{
    "model": "mlx-community/Qwen2.5-VL-7B-Instruct-4bit",
    "messages": [
      {
        "role": "user",
        "content": [
          {"type": "text", "text": "Where is the Add to Cart button located?"},
          {"type": "input_image", "image_url": "/path/to/long_screenshot.png"}
        ]
      }
    ],
    "max_tokens": 200,
    "max_pixels": 10035200
  }'
"""

# Or with the Python client:

"""
import requests
import json

response = requests.post(
    "http://localhost:8080/chat/completions",
    json={
        "model": "mlx-community/Qwen2.5-VL-7B-Instruct-4bit",
        "messages": [
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": "Where is the Add to Cart button located?"},
                    {"type": "input_image", "image_url": "/path/to/long_screenshot.png"}
                ]
            }
        ],
        "max_tokens": 200,
        "max_pixels": 10035200  # ~10 megapixels
    },
    stream=True
)

for line in response.iter_lines():
    if line:
        print(line.decode())
"""
