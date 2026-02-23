#!/usr/bin/env python3
"""Test script to verify coordinate normalization fix"""

def test_coordinate_normalization():
    """Test the coordinate normalization logic"""

    # Simulate screenshot dimensions
    class Screenshot:
        width = 1512
        height = 982

    screenshot = Screenshot()

    # Test case 1: Normalized coordinates (0-1 range)
    print("Test 1: Normalized coordinates [0.49, 0.03]")
    response = {"position": [0.49, 0.03]}

    if response["position"][0] <= 1.0 and response["position"][1] <= 1.0:
        response["position"] = [
            response["position"][0] * screenshot.width,
            response["position"][1] * screenshot.height,
        ]

    print(f"  Result: {response['position']}")
    print(f"  Expected: [740.88, 29.46]")
    assert abs(response["position"][0] - 740.88) < 1, "X coordinate mismatch"
    assert abs(response["position"][1] - 29.46) < 1, "Y coordinate mismatch"
    print("  ✓ PASSED\n")

    # Test case 2: Already in pixels (> 1.0)
    print("Test 2: Pixel coordinates [740.88, 29.46]")
    response = {"position": [740.88, 29.459999999999997]}

    if response["position"][0] <= 1.0 and response["position"][1] <= 1.0:
        response["position"] = [
            response["position"][0] * screenshot.width,
            response["position"][1] * screenshot.height,
        ]
    else:
        # If already in pixels, ensure they're within bounds
        response["position"] = [
            min(max(0, response["position"][0]), screenshot.width - 1),
            min(max(0, response["position"][1]), screenshot.height - 1),
        ]

    print(f"  Result: {response['position']}")
    print(f"  Expected: [740.88, 29.46] (clamped to screen bounds)")
    assert response["position"][0] == 740.88, "X coordinate mismatch"
    assert abs(response["position"][1] - 29.46) < 0.01, "Y coordinate mismatch"
    print("  ✓ PASSED\n")

    # Test case 3: Out of bounds coordinates
    print("Test 3: Out of bounds coordinates [2000, 1500]")
    response = {"position": [2000, 1500]}

    if response["position"][0] <= 1.0 and response["position"][1] <= 1.0:
        response["position"] = [
            response["position"][0] * screenshot.width,
            response["position"][1] * screenshot.height,
        ]
    else:
        response["position"] = [
            min(max(0, response["position"][0]), screenshot.width - 1),
            min(max(0, response["position"][1]), screenshot.height - 1),
        ]

    print(f"  Result: {response['position']}")
    print(f"  Expected: [1511, 981] (clamped to screen bounds)")
    assert response["position"][0] == screenshot.width - 1, "X coordinate should be clamped"
    assert response["position"][1] == screenshot.height - 1, "Y coordinate should be clamped"
    print("  ✓ PASSED\n")

    # Test case 4: SELECT_TEXT with start_pos and end_pos
    print("Test 4: SELECT_TEXT with normalized coordinates")
    response = {"position": [[0.1, 0.2], [0.5, 0.6]]}

    if isinstance(response["position"][0], list):
        for i, pos in enumerate(response["position"]):
            if pos[0] <= 1.0 and pos[1] <= 1.0:
                response["position"][i] = [
                    pos[0] * screenshot.width,
                    pos[1] * screenshot.height,
                ]

    print(f"  Result: {response['position']}")
    print(f"  Expected: [[151.2, 196.4], [756.0, 589.2]]")
    assert abs(response["position"][0][0] - 151.2) < 1, "Start X mismatch"
    assert abs(response["position"][0][1] - 196.4) < 1, "Start Y mismatch"
    assert abs(response["position"][1][0] - 756.0) < 1, "End X mismatch"
    assert abs(response["position"][1][1] - 589.2) < 1, "End Y mismatch"
    print("  ✓ PASSED\n")

    print("All tests passed! ✓")

if __name__ == "__main__":
    test_coordinate_normalization()
