#!/usr/bin/env python3
"""Test script to verify torchvision import works"""

print("Testing torchvision import...")
try:
    import torchvision
    print(f"✓ torchvision imported successfully: {torchvision.__version__}")
except ImportError as e:
    print(f"✗ torchvision import failed: {e}")
    exit(1)

print("\nTesting MLX-VLM import...")
try:
    from mlx_vlm import load
    print("✓ MLX-VLM imported successfully")
except ImportError as e:
    print(f"✗ MLX-VLM import failed: {e}")
    exit(1)

print("\nTesting Qwen2.5-VL model loading...")
try:
    print("Loading model (this may take a while)...")
    model, processor = load(
        "mlx-community/Qwen2.5-VL-7B-Instruct-4bit",
        trust_remote_code=True,
        processor_kwargs={"use_fast": True}
    )
    print("✓ Model loaded successfully")
    print("\n=== ALL TESTS PASSED ===")
except Exception as e:
    print(f"✗ Model loading failed: {e}")
    import traceback
    traceback.print_exc()
    exit(1)
