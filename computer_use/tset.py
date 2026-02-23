import mlx.core as mx
from mlx_vlm import load, generate
from mlx_vlm.prompt_utils import apply_chat_template
from mlx_vlm.utils import load_config
from PIL import Image

# Load the model
model_path = "mlx-community/Qwen2.5-VL-7B-Instruct-4bit"
model, processor = load(model_path)
config = load_config(model_path)

# Limits for Qwen2-VL to prevent OOM
# IMPORTANT: These limits control how much of the image the model can "see"
# Higher MAX_PIXELS = model can see more detail but uses more memory
MIN_PIXELS = 256 * 28 * 28  # ~200K pixels
MAX_PIXELS = 3200 * 28 * 28  # ~2.5M pixels (increased from 1280*28*28 to allow taller images)
IMAGE_FACTOR = 28  # Images must be divisible by this factor

# Override the processor's max_pixels to allow larger images
if hasattr(processor, 'image_processor'):
    if hasattr(processor.image_processor, 'max_pixels'):
        processor.image_processor.max_pixels = MAX_PIXELS
        print(f"✓ Updated processor.image_processor.max_pixels to {MAX_PIXELS:,}")
    if hasattr(processor.image_processor, 'min_pixels'):
        processor.image_processor.min_pixels = MIN_PIXELS
        print(f"✓ Updated processor.image_processor.min_pixels to {MIN_PIXELS:,}")

# Pre-downscaling limits (before processor resizing)
MAX_SCREENSHOT_SIDE = 2800  # Increased to allow taller images
MIN_SCREENSHOT_WIDTH = 900  # Ensure text remains readable

def _downscale_image(img: Image.Image, max_side: int = MAX_SCREENSHOT_SIDE) -> Image.Image:
    """
    Downscale image to prevent generating too many tokens while maintaining readability.

    Strategy:
    1. If image is reasonably sized, keep as-is
    2. If image is very tall (full-page screenshot), maintain minimum width
    3. Scale based on the larger dimension, but enforce minimum width
    """
    if img.mode != "RGB":
        img = img.convert("RGB")

    w, h = img.size

    # If image is already small enough, return as-is
    if w <= max_side and h <= max_side:
        return img

    # Calculate scale based on maximum dimension
    scale = min(1.0, max_side / float(max(w, h)))

    new_w = max(1, int(w * scale))
    new_h = max(1, int(h * scale))

    # CRITICAL FIX: For tall images, ensure minimum width for text readability
    # Full-page screenshots can be very tall, making width too narrow
    if new_w < MIN_SCREENSHOT_WIDTH and h > w * 2:  # Image is > 2:1 aspect ratio
        # Recalculate scale to maintain minimum width
        scale = MIN_SCREENSHOT_WIDTH / float(w)
        new_w = MIN_SCREENSHOT_WIDTH
        new_h = max(1, int(h * scale))

    # Use BICUBIC resampling for high quality resize
    try:
        # For Pillow >= 9.1.0
        resampling = Image.Resampling.BICUBIC
    except AttributeError:
        # For older Pillow versions
        resampling = 3  # PIL.Image.BICUBIC constant value

    return img.resize((new_w, new_h), resampling)


# Prepare input
img_path = "/Users/churaiv/IdeaProjects/prijs-ai/data/executions/20260119_133321/03_final_for_vision_analysis.png"
original_img = Image.open(img_path)
print(f"\n{'='*80}")
print(f"IMAGE DIAGNOSTICS:")
print(f"{'='*80}")
print(f"Original image size: {original_img.size} (width x height)")
print(f"Original aspect ratio: {original_img.size[0]/original_img.size[1]:.2f} (width/height)")

downscaled_img = _downscale_image(original_img)
print(f"\nDownscaled image size: {downscaled_img.size} (width x height)")
print(f"Downscaled aspect ratio: {downscaled_img.size[0]/downscaled_img.size[1]:.2f}")
print(f"Scale factor: {downscaled_img.size[0]/original_img.size[0]:.2f}x")

# Calculate pixels for Qwen2-VL model
pixels = downscaled_img.size[0] * downscaled_img.size[1]
print(f"\nTotal pixels: {pixels:,}")
print(f"MIN_PIXELS limit: {MIN_PIXELS:,}")
print(f"MAX_PIXELS limit: {MAX_PIXELS:,}")
print(f"Within limits: {MIN_PIXELS <= pixels <= MAX_PIXELS}")

# Calculate what the processor will actually resize to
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
    print(f"\n⚠ Image will be further resized by processor:")
    print(f"  Beta (scale factor): {beta:.4f}")
    print(f"  Final size sent to model: {w_bar}x{h_bar} = {w_bar * h_bar:,} pixels")
    print(f"  This is {(1/beta)*100:.1f}% of your downscaled image")
    print(f"  This is {(w_bar/original_img.size[0])*100:.1f}% of original width")
    print(f"  This is {(h_bar/original_img.size[1])*100:.1f}% of original height")
else:
    print(f"\n✓ Image is within limits and will be sent as-is to model")
    print(f"  Final size: {w_bar}x{h_bar} = {w_bar * h_bar:,} pixels")

# Save downscaled image for inspection
debug_path = "/Users/churaiv/IdeaProjects/prijs-ai/data/executions/20260119_161855/03_final_for_vision_analysis.png"
downscaled_img.save(debug_path)
print(f"\n✓ Saved downscaled image to: {debug_path}")
print(f"{'='*80}\n")

image = [downscaled_img]

# Product name to help identify where product information starts
product_name = "Original House Blend"

prompt = f"""You are a UI testing assistant analyzing a FULL PAGE SCREENSHOT of a product webpage.

IMPORTANT: You are seeing the ENTIRE webpage from the top navigation to the bottom footer in one single image.

Your task: Locate the "Product Hero Section" - the main product area where customers make purchasing decisions.

The Product Hero Section contains:
- Product title: "{product_name}"
- Product image (coffee bag photo)
- Price information
- Quantity selector
- "Add to Cart" or "Buy Now" button

ABOVE the Product Hero Section you'll see:
- Site header with purple navigation bar
- Logo and menu links

BELOW the Product Hero Section you'll see:
- Detailed product descriptions
- Partner information  
- Shipping details
- Reviews/testimonials
- Footer with links

INSTRUCTIONS:
1. First, verify you can see the entire page by describing:
   - What's at the VERY TOP? (should be header/navigation)
   - What's at the VERY BOTTOM? (should be footer with "About Us", "FAQ", etc.)

2. Then locate the Product Hero Section and measure:
   - Where does the product title "{product_name}" appear? (% from top)
   - Where does the "Add to Cart" button END? (% from top)

IMPORTANT: The Product Hero Section is typically just ONE section of the page, not the entire page. It usually occupies the top portion AFTER the header but BEFORE the detailed descriptions.

Think step-by-step:
1. Identify the page boundaries (top header, bottom footer)
2. Find the product title within the page
3. Find the Add to Cart button
4. Calculate their positions as percentages of the FULL PAGE height

Output format:
First write your observations, then end with:
OFFSET: <0.00 to 1.00 representing where title starts>
HEIGHT: <0.00 to 1.00 representing distance from title to end of button>"""
# Apply chat template
formatted_prompt = apply_chat_template(
    processor, config, prompt, num_images=len(image)
)

# DIAGNOSTIC: Check what the processor does to the image
print(f"\n{'='*80}")
print(f"PROCESSOR DIAGNOSTICS:")
print(f"{'='*80}")
try:
    # Process the image to see what actually gets sent to the model
    if hasattr(processor, 'image_processor'):
        proc = processor.image_processor
        if hasattr(proc, 'min_pixels') and hasattr(proc, 'max_pixels'):
            print(f"Processor min_pixels: {proc.min_pixels:,}")
            print(f"Processor max_pixels: {proc.max_pixels:,}")
        else:
            print("Processor doesn't have min_pixels/max_pixels attributes")

    # Try to process the image and check dimensions
    inputs = processor(text=formatted_prompt, images=image, return_tensors="np")
    if 'pixel_values' in inputs:
        pixel_values = inputs['pixel_values']
        print(f"\nProcessed pixel_values shape: {pixel_values.shape}")
        print(f"This means the model sees: {pixel_values.shape} tokens/patches")

    if 'image_grid_thw' in inputs:
        grid = inputs['image_grid_thw']
        print(f"Image grid (T,H,W patches): {grid}")
        if len(grid.shape) > 1 and grid.shape[0] > 0:
            t, h, w = grid[0]
            print(f"Grid interpretation: {t} temporal x {h} height x {w} width patches")
            print(f"Total patches visible to model: {int(t * h * w)}")
except Exception as e:
    print(f"Could not analyze processor: {e}")
print(f"{'='*80}\n")

# Generate output
output = generate(model, processor, formatted_prompt, image, verbose=True, max_tokens=22200)
print("\n" + "="*80)
print("FINAL OUTPUT:")
print(output)
print("="*80)

# Parse the output
try:
    text = output.text if hasattr(output, 'text') else str(output)
    print("\nParsing response...")

    # Extract values using regex or simple parsing
    import re
    import json

    offset = None
    height = None

    # Try plain text format first (OFFSET: / HEIGHT:)
    offset_match = re.search(r'OFFSET:\s*([\d.]+)', text)
    height_match = re.search(r'HEIGHT:\s*([\d.]+)', text)

    if offset_match and height_match:
        offset = float(offset_match.group(1))
        height = float(height_match.group(1))
    else:
        # Try JSON format
        print("Plain text format not found, trying JSON...")
        try:
            # Extract JSON from markdown blocks if present
            json_text = text
            if "```json" in json_text:
                json_text = json_text.split("```json")[1].split("```")[0].strip()
            elif "```" in json_text:
                json_text = json_text.split("```")[1].split("```")[0].strip()

            # Look for JSON object pattern
            json_match = re.search(r'\{[^}]+\}', json_text, re.DOTALL)
            if json_match:
                json_str = json_match.group(0)
                # Try to extract just the numeric values if full JSON parsing fails
                offset_json = re.search(r'"product_area_offset":\s*([\d.]+)', json_str)
                height_json = re.search(r'"product_area_height":\s*([\d.]+)', json_str)
                if offset_json and height_json:
                    offset = float(offset_json.group(1))
                    height = float(height_json.group(1))
        except Exception as json_error:
            print(f"JSON parsing failed: {json_error}")

    if offset is not None and height is not None:
        print(f"\n✓ Successfully parsed:")
        print(f"  Product area starts at: {offset*100:.1f}% from top")
        print(f"  Product area height: {height*100:.1f}% of page")
        print(f"  Product area ends at: {(offset+height)*100:.1f}% from top")

        if 0 <= offset <= 1 and 0 <= height <= 1:
            print("\n✓ Values are in valid range [0.0-1.0]")
        else:
            print(f"\n⚠ Warning: Values outside expected range")
    else:
        print(f"\n✗ Could not find OFFSET and HEIGHT in response")
        print(f"Response text: {text[:500]}")

except Exception as e:
    print(f"\n✗ Error parsing output: {e}")
