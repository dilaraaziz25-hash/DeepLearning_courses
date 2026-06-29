"""
Test module for testing the pi calculation function from main.py
"""

from DeepLearning.TextEditor.main import calculate_pi_to_5_digits


def test_pi_calculation():
    """Test the calculate_pi_to_5_digits function"""
    
    print("=" * 60)
    print("Testing Pi Calculation Function")
    print("=" * 60)
    
    # Call the function
    pi_result = calculate_pi_to_5_digits()
    
    print(f"\nCalculated Pi value: {pi_result}")
    
    # The actual value of pi to many decimal places is: 3.14159265358979...
    expected_pi = 3.14159
    
    print(f"Expected Pi (to 5 decimal places): {expected_pi}")
    
    # Check if the result matches the expected value to 5 decimal places
    rounded_result = round(pi_result, 5)
    
    if rounded_result == expected_pi:
        print(f"\n✓ Test PASSED: Pi calculated correctly to 5 decimal places!")
    else:
        print(f"\n✗ Test FAILED: Expected {expected_pi}, got {rounded_result}")
    
    # Additional detailed info
    print(f"\nDetailed breakdown:")
    print(f"  Full calculated value:     {pi_result}")
    print(f"  Rounded to 5 decimals:     {rounded_result}")
    print(f"  Actual pi value:           3.14159265358979...")
    print(f"  Difference from actual:    {abs(pi_result - 3.14159265358979):.12f}")
    
    # Additional validation checks
    print(f"\nAdditional validation:")
    print(f"  First digit: 3      {'✓' if str(pi_result)[0] == '3' else '✗'}")
    print(f"  Second digit: 1     {'✓' if str(pi_result)[2] == '1' else '✗'}")
    print(f"  Third digit: 4      {'✓' if str(pi_result)[3] == '4' else '✗'}")
    print(f"  Fourth digit: 1     {'✓' if str(pi_result)[4] == '1' else '✗'}")
    print(f"  Fifth digit: 5      {'✓' if str(pi_result)[5] == '5' else '✗'}")
    
    print("\n" + "=" * 60)


if __name__ == "__main__":
    test_pi_calculation()
