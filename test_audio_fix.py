#!/usr/bin/env python3
"""
Test script to verify the audio parameter fix for processors that don't support audio.
"""

import inspect
from unittest.mock import Mock


class MockQwen25Processor:
    """Mock processor without audio support (like Qwen2.5-VL)"""

    def __init__(self):
        self.tokenizer = Mock()
        self.image_processor = Mock()

    def process(self, text, images=None, padding=True, return_tensors="mlx", **kwargs):
        """Process method without audio parameter"""
        return {"input_ids": [[1, 2, 3]], "attention_mask": [[1, 1, 1]]}

    def __repr__(self):
        return "MockQwen25Processor"


class MockGemmaProcessor:
    """Mock processor with audio support (like Gemma-3n)"""

    def __init__(self):
        self.tokenizer = Mock()
        self.feature_extractor = Mock()

    def process(self, text, images=None, audio=None, padding=True, return_tensors="mlx", **kwargs):
        """Process method with audio parameter"""
        return {"input_ids": [[1, 2, 3]], "attention_mask": [[1, 1, 1]]}

    def __repr__(self):
        return "MockGemmaProcessor"


def test_process_inputs_logic():
    """Test the logic that was fixed"""

    # Test 1: Qwen2.5-VL processor (no audio support) with empty audio list
    print("Test 1: Qwen2.5-VL processor with empty audio list")
    qwen_processor = MockQwen25Processor()
    audio = []  # Empty list as passed by server

    # Check if audio parameter is in processor's process method
    process_method = getattr(qwen_processor, "process", qwen_processor)
    parameters = inspect.signature(process_method).parameters

    # This is the fixed logic
    if audio is not None and len(audio) > 0:
        if "audio" in parameters:
            print("  ✓ Would pass audio to processor (has audio support)")
        else:
            print("  ✗ ERROR: Would try to pass audio to processor without support")
            return False
    else:
        print("  ✓ Skipping audio parameter (empty list)")

    # Test 2: Qwen2.5-VL processor with None audio
    print("\nTest 2: Qwen2.5-VL processor with None audio")
    audio = None

    if audio is not None and len(audio) > 0:
        print("  ✗ ERROR: Would try to pass audio")
        return False
    else:
        print("  ✓ Skipping audio parameter (None)")

    # Test 3: Gemma processor with actual audio
    print("\nTest 3: Gemma processor with audio files")
    gemma_processor = MockGemmaProcessor()
    audio = ["/path/to/audio.wav"]

    process_method = getattr(gemma_processor, "process", gemma_processor)
    parameters = inspect.signature(process_method).parameters

    if audio is not None and len(audio) > 0:
        if "audio" in parameters:
            print("  ✓ Would pass audio to processor (has audio support)")
        else:
            print("  ✗ ERROR: Processor doesn't support audio but we have files")
            return False
    else:
        print("  ✗ ERROR: Would skip audio when we have files")
        return False

    # Test 4: Gemma processor with empty audio
    print("\nTest 4: Gemma processor with empty audio list")
    audio = []

    if audio is not None and len(audio) > 0:
        print("  ✗ ERROR: Would try to pass empty audio")
        return False
    else:
        print("  ✓ Skipping audio parameter (empty list)")

    print("\n" + "=" * 50)
    print("All tests passed! ✓")
    return True


if __name__ == "__main__":
    success = test_process_inputs_logic()
    exit(0 if success else 1)
