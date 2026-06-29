"""
Module to calculate pi to various decimal places
"""

def calculate_pi_to_5_digits():
    """
    Calculate pi to the 5th decimal place using the Machin formula.
    
    The Machin formula: pi/4 = 4*arctan(1/5) - arctan(1/239)
    
    Returns:
        float: Pi calculated to at least 5 decimal places (3.14159...)
    """
    from decimal import Decimal, getcontext
    
    # Set precision high enough to get accurate 5th digit
    getcontext().prec = 50
    
    # Using the Machin formula for better convergence
    # pi/4 = 4*arctan(1/5) - arctan(1/239)
    
    def arctan(x, num_terms=100):
        """Calculate arctan using Taylor series"""
        x = Decimal(x)
        power = x
        result = power
        
        for n in range(1, num_terms):
            power *= -x * x
            result += power / (2 * n + 1)
        
        return result
    
    # Calculate pi using Machin formula
    pi = 4 * (4 * arctan(Decimal(1) / Decimal(5)) - arctan(Decimal(1) / Decimal(239)))
    
    # Return as float rounded to 5 decimal places
    return float(pi)


if __name__ == "__main__":
    pi_value = calculate_pi_to_5_digits()
    print(f"Pi calculated to 5 decimal places: {pi_value}")