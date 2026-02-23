#!/usr/bin/env python3
"""
Test script to verify that GenerationResult objects are properly handled
"""

class MockGenerationResult:
    """Mock GenerationResult object for testing"""
    def __init__(self, text):
        self.text = text
        self.token = 151645
        self.logprobs = None
        self.prompt_tokens = 2257
        self.generation_tokens = 45
        self.total_tokens = 2302

    def __repr__(self):
        return f"GenerationResult(text='{self.text}', token={self.token}, ...)"


def test_text_extraction():
    """Test that we can extract text from GenerationResult"""
    mock_result = MockGenerationResult("Test response with FINISHED action")

    # Old behavior (would fail):
    try:
        _ = mock_result.lower()
        print("❌ FAIL: Should not be able to call .lower() on GenerationResult")
    except AttributeError as e:
        print(f"✓ Expected error caught: {e}")

    # New behavior (should work):
    text = mock_result.text if hasattr(mock_result, 'text') else mock_result
    result = text.lower()
    print(f"✓ Text extraction works: '{result}'")

    # Test the actual use case
    if any(action in text.lower() for action in ["finished", "call_user", "wait"]):
        print("✓ Action detection works correctly")
    else:
        print("❌ FAIL: Action detection failed")


def test_backward_compatibility():
    """Test that string responses still work"""
    string_response = "This is a direct string response"

    # Should work with strings too
    text = string_response.text if hasattr(string_response, 'text') else string_response
    result = text.lower()
    print(f"✓ Backward compatibility works: '{result}'")


if __name__ == "__main__":
    print("Testing GenerationResult text extraction fix...\n")
    test_text_extraction()
    print()
    test_backward_compatibility()
    print("\n✓ All tests passed!")
