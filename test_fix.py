#!/usr/bin/env python3
"""Test script to verify the transformers patch works"""

import sys
import logging

# Set up logging to see debug messages
logging.basicConfig(level=logging.DEBUG)

print(f"Python version: {sys.version}")
print(f"Python path: {sys.path[:3]}")

sys.path.insert(0, '/Users/churaiv/IdeaProjects/mlx-vlm')

# Check if the patch is applied
print("\n=== Checking patch status ===")
try:
    from transformers.models.auto import video_processing_auto
    func = video_processing_auto.video_processor_class_from_name
    print(f"video_processor_class_from_name function: {func.__name__}")
    print(f"Function docstring: {func.__doc__}")

    # Test the function directly with None
    print("\nTesting function with None input...")
    result = func(None)
    print(f"Result: {result}")

    # Test with VIDEO_PROCESSOR_MAPPING_NAMES being None
    from transformers.models.auto.video_processing_auto import VIDEO_PROCESSOR_MAPPING_NAMES
    print(f"\nVIDEO_PROCESSOR_MAPPING_NAMES: {VIDEO_PROCESSOR_MAPPING_NAMES}")

except Exception as e:
    print(f"Error checking patch: {e}")
    import traceback
    traceback.print_exc()

print("\n=== Importing mlx_vlm ===")
# Import the patched utils module
from mlx_vlm import utils

print("\n=== Testing processor loading ===")
# Try to load the processor
try:
    model_path = "mlx-community/Qwen2-VL-2B-Instruct-4bit"
    print(f"Testing processor loading for {model_path}...")
    processor = utils.load_processor(model_path, add_detokenizer=False, trust_remote_code=True)
    print("✓ Processor loaded successfully!")
    print(f"Processor type: {type(processor)}")
except Exception as e:
    print(f"✗ Error loading processor: {e}")
    import traceback
    traceback.print_exc()
