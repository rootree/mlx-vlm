import mlx.core as mx
from mlx_vlm import load, generate
from mlx_vlm.prompt_utils import apply_chat_template
from mlx_vlm.utils import load_config
from PIL import Image
import json

print("Loading model...")
# Load the model
model_path = "mlx-community/Qwen2-VL-2B-Instruct-4bit"
model, processor = load(model_path)
config = load_config(model_path)
print("Model loaded successfully!")

# Simple image resize
def resize_image(img_path, max_size=1024):
    img = Image.open(img_path)
    if img.mode != "RGB":
        img = img.convert("RGB")

    w, h = img.size
    if max(w, h) > max_size:
        scale = max_size / max(w, h)
        new_w = int(w * scale)
        new_h = int(h * scale)
        img = img.resize((new_w, new_h), Image.Resampling.BICUBIC)

    print(f"Image size: {img.size}")
    return img

# Load image
try:
    image = [resize_image("/Users/churaiv/IdeaProjects/prijs-ai/data/executions/20260119_133321/03_final_for_vision_analysis.png")]
    print("Image loaded successfully!")
except Exception as e:
    print(f"Error loading image: {e}")
    print("Please provide a valid image path")
    exit(1)

# Improved prompt focusing on visual landmarks
prompt = """Look at this product page screenshot carefully.

I need you to measure where the product information section is located on the page.

WHAT TO LOOK FOR:
1. HEADER (exclude this): Logo, navigation menu, search bar at the very top
2. PRODUCT AREA (measure this): 
   - Product title/name
   - Product image(s)
   - Price display
   - Size/color/options selector
   - "Add to cart" or "Buy" button
3. BELOW PRODUCT (exclude this): Recommendations, related products, footer

MEASUREMENT TASK:
Look at the vertical position of these elements. If the page is 100% tall:
- What % from the top does the PRODUCT TITLE appear? (not the header, the actual product name)
- What % from the top does the "Add to cart" button or last product option appear?

Calculate:
- product_area_offset: % where product title starts (example: 0.15 means 15% from top)
- product_area_height: % of page the product section occupies (example: 0.40 means 40% of page)

RESPOND WITH ONLY THIS JSON (no markdown, no extra fields):
{"product_area_offset": <value>, "product_area_height": <value>}"""

# Apply chat template
print("Applying chat template...")
formatted_prompt = apply_chat_template(
    processor, config, prompt, num_images=len(image)
)

# Generate output
print("Generating response...")
output = generate(
    model,
    processor,
    formatted_prompt,
    image,
    verbose=False,
    max_tokens=150,
    temp=0.3  # Lower temperature for more focused responses
)

print("\n" + "="*80)
print("RAW OUTPUT:")
print(output)
print("="*80)

# Try to parse JSON from output
try:
    # Extract JSON if wrapped in markdown
    text = output.text if hasattr(output, 'text') else str(output)

    # Remove markdown code blocks if present
    if "```json" in text:
        text = text.split("```json")[1].split("```")[0].strip()
    elif "```" in text:
        text = text.split("```")[1].split("```")[0].strip()

    # Try to parse
    result = json.loads(text)
    print("\nPARSED RESULT:")
    print(json.dumps(result, indent=2))

    # Validate values
    offset = result.get("product_area_offset", -1)
    height = result.get("product_area_height", -1)

    if 0 <= offset <= 1 and 0 <= height <= 1:
        print(f"\n✓ Valid measurements:")
        print(f"  Product area starts at: {offset*100:.1f}% from top")
        print(f"  Product area height: {height*100:.1f}% of page")
        print(f"  Product area ends at: {(offset+height)*100:.1f}% from top")
    else:
        print(f"\n✗ Warning: Values out of expected range [0.0-1.0]")

except json.JSONDecodeError as e:
    print(f"\n✗ Failed to parse JSON: {e}")
    print("The model may need a better prompt or the response format is incorrect")
except Exception as e:
    print(f"\n✗ Error: {e}")
