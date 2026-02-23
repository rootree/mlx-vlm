#!/usr/bin/env python3
"""
Check image processor settings and calculate if an image will be resized.
Usage: python check_image_limits.py [image_path] [model_path]
"""

import sys
import math
from PIL import Image


def check_image_limits(image_path, model_path="mlx-community/Qwen2.5-VL-7B-Instruct-4bit"):
    """Check if an image will be resized by the processor"""

    print("=" * 70)
    print("Image Visibility Checker")
    print("=" * 70)

    # Load image
    try:
        img = Image.open(image_path)
        width, height = img.size
        total_pixels = width * height
        aspect_ratio = width / height

        print(f"\n📸 Image Information:")
        print(f"   Path: {image_path}")
        print(f"   Size: {width}×{height} pixels")
        print(f"   Total pixels: {total_pixels:,}")
        print(f"   Aspect ratio: {aspect_ratio:.2f} {'(landscape)' if aspect_ratio > 1 else '(portrait)' if aspect_ratio < 1 else '(square)'}")

        # Classify image type
        if height > width * 2:
            print(f"   Type: ⚠️  Very tall/long image (height is {height/width:.1f}x the width)")
        elif width > height * 2:
            print(f"   Type: ⚠️  Very wide image (width is {width/height:.1f}x the height)")
        else:
            print(f"   Type: ✅ Normal aspect ratio")

    except Exception as e:
        print(f"❌ Error loading image: {e}")
        return

    # Load model processor
    try:
        print(f"\n🤖 Loading model processor...")
        from mlx_vlm import load
        model, processor = load(model_path)

        if hasattr(processor, 'image_processor'):
            proc = processor.image_processor

            if hasattr(proc, 'max_pixels'):
                max_pixels = proc.max_pixels
                min_pixels = proc.min_pixels if hasattr(proc, 'min_pixels') else None

                print(f"\n⚙️  Processor Settings:")
                print(f"   Model: {model_path}")
                print(f"   max_pixels: {max_pixels:,}")
                if min_pixels:
                    print(f"   min_pixels: {min_pixels:,}")

                # Calculate max dimensions
                max_side = int(math.sqrt(max_pixels))
                print(f"   Approx max dimensions: {max_side}×{max_side}")

                # Check if image will be resized
                print(f"\n🔍 Analysis:")
                if total_pixels > max_pixels:
                    ratio = math.sqrt(max_pixels / total_pixels)
                    new_width = int(width * ratio)
                    new_height = int(height * ratio)
                    detail_loss = (1 - ratio) * 100

                    print(f"   ⚠️  Image WILL BE RESIZED (exceeds max_pixels)")
                    print(f"   Original: {width}×{height} = {total_pixels:,} pixels")
                    print(f"   Resized to: {new_width}×{new_height} = {new_width*new_height:,} pixels")
                    print(f"   Scale factor: {ratio:.3f} ({ratio*100:.1f}%)")
                    print(f"   Detail loss: {detail_loss:.1f}%")

                    if detail_loss > 50:
                        print(f"\n   🚨 WARNING: Significant detail loss!")
                        print(f"      The model will see less than half the original detail.")
                        print(f"      Positions and small text may be misinterpreted.")
                    elif detail_loss > 25:
                        print(f"\n   ⚠️  CAUTION: Moderate detail loss")
                        print(f"      Some fine details may be lost.")

                    # Suggest new max_pixels
                    suggested_max_pixels = total_pixels
                    # Round up to nearest 28*28 block (for Qwen models)
                    blocks = math.ceil(math.sqrt(suggested_max_pixels) / 28)
                    suggested_max_pixels = (blocks * 28) ** 2

                    print(f"\n💡 Recommendation:")
                    print(f"   To see full image detail, increase max_pixels to:")
                    print(f"   processor.image_processor.max_pixels = {suggested_max_pixels:,}")
                    print(f"\n   Example code:")
                    print(f"   ```python")
                    print(f"   from mlx_vlm import load")
                    print(f"   model, processor = load('{model_path}')")
                    print(f"   processor.image_processor.max_pixels = {suggested_max_pixels}")
                    print(f"   # Now use processor for generation...")
                    print(f"   ```")

                elif total_pixels < min_pixels:
                    ratio = math.sqrt(min_pixels / total_pixels)
                    new_width = int(width * ratio)
                    new_height = int(height * ratio)

                    print(f"   ℹ️  Image WILL BE UPSCALED (below min_pixels)")
                    print(f"   Original: {width}×{height} = {total_pixels:,} pixels")
                    print(f"   Upscaled to: {new_width}×{new_height} = {new_width*new_height:,} pixels")
                    print(f"   Scale factor: {ratio:.3f} ({ratio*100:.1f}%)")
                else:
                    print(f"   ✅ Image fits within limits - NO RESIZING")
                    print(f"   The model will see the full resolution image.")

            else:
                print(f"   ❌ Processor doesn't have max_pixels attribute")
        else:
            print(f"   ❌ Processor doesn't have image_processor attribute")

    except Exception as e:
        print(f"❌ Error loading model: {e}")
        print(f"\nNote: Make sure you have mlx-vlm installed:")
        print(f"   pip install mlx-vlm")
        return

    print("\n" + "=" * 70)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python check_image_limits.py <image_path> [model_path]")
        print("\nExample:")
        print("  python check_image_limits.py screenshot.png")
        print("  python check_image_limits.py screenshot.png mlx-community/Qwen2.5-VL-7B-Instruct-4bit")
        sys.exit(1)

    image_path = sys.argv[1]
    model_path = sys.argv[2] if len(sys.argv) > 2 else "mlx-community/Qwen2.5-VL-7B-Instruct-4bit"

    check_image_limits(image_path, model_path)
