"""
Test module for testing the pi calculation function
"""

from DeepLearning.TextEditor.main import calculate_pi_to_5_digits


def test_pi_calculation():
    """Test the calculate_pi_to_5_digits function"""
    
    print("=" * 50)
    print("Testing Pi Calculation Function")
    print("=" * 50)
    
    # Call the function
    pi_result = calculate_pi_to_5_digits()
    
    print(f"\nCalculated Pi value: {pi_result}")
    
    # The actual value of pi to many decimal places is: 3.14159265358979...
    expected_pi = 3.14159
    
    print(f"Expected Pi (to 5 digits): {expected_pi}")
    
    # Check if the result matches the expected value to 5 decimal places
    if round(pi_result, 5) == expected_pi:
        print("\n✓ Test PASSED: Pi calculated correctly to 5 decimal places!")
    else:
        print(f"\n✗ Test FAILED: Expected {expected_pi}, got {round(pi_result, 5)}")
    
    # Additional info
    print(f"\nDetailed breakdown:")
    print(f"  Full calculated value: {pi_result}")
    print(f"  Rounded to 5 decimals: {round(pi_result, 5)}")
    print(f"  Difference from expected: {abs(pi_result - 3.14159265358979):.10f}")
    print("\n" + "=" * 50)


if __name__ == "__main__":
    test_pi_calculation()
