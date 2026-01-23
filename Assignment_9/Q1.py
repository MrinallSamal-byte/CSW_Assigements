"""
Assignment 9 - Question 1
Generate 100 equally spaced values between −20 and 25 using np.linspace().
"""

import numpy as np

def generate_linspace_values(start=-20, end=25, num=100):
    """
    Generate equally spaced values using np.linspace().
    
    Args:
        start: Start value
        end: End value
        num: Number of values
    
    Returns:
        numpy.ndarray: Array of equally spaced values
    """
    return np.linspace(start, end, num)

if __name__ == "__main__":
    values = generate_linspace_values()
    
    print("Generated 100 equally spaced values between -20 and 25")
    print("="*60)
    print(f"\nFirst 10 values:\n{values[:10]}")
    print(f"\nLast 10 values:\n{values[-10:]}")
    print(f"\nShape: {values.shape}")
    print(f"Min value: {values.min()}")
    print(f"Max value: {values.max()}")
    print(f"Step size: {values[1] - values[0]:.4f}")
    print(f"\nAll values:\n{values}")

# Solution for Question 1

def main():
    """Main function for Question 1"""
    # TODO: Implement solution
    pass

if __name__ == "__main__":
    main()
