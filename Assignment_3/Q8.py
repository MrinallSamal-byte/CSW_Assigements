"""
Assignment 3 - Question 8
Question 8 for Assignment 3
"""

# Solution for Question 8

import sys

def calculate_sum_from_args():
    """
    Calculate sum of numbers from command-line arguments.
    Uses sys.argv to accept numbers and prints their sum.
    """
    print("Command-Line Arguments Sum Calculator")
    print("="*60)
    
    # Get command-line arguments (skip first one which is filename)
    args = sys.argv[1:]
    
    if not args:
        print("Usage: python Q8.py <num1> <num2> <num3> ...")
        print("Example: python Q8.py 10 20 30 40")
        return
    
    # Convert arguments to numbers and calculate sum
    numbers = []
    errors = []
    
    for arg in args:
        try:
            num = float(arg)
            numbers.append(num)
        except ValueError:
            errors.append(arg)
    
    # Display errors if any
    if errors:
        print("\nErrors found:")
        for invalid in errors:
            print(f"  Error: Invalid input '{invalid}'. Please enter only numbers.")
        
        if numbers:
            print("\nValid numbers found:", numbers)
    
    # Calculate and display sum if we have valid numbers
    if numbers:
        total = sum(numbers)
        print(f"\nSum of numbers: {total}")
        print(f"Number of values: {len(numbers)}")
        print(f"Average: {total / len(numbers):.2f}")
    else:
        print("\nNo valid numbers provided.")

def main():
    """Main function for Question 8"""
    # If run directly with arguments, process them
    if len(sys.argv) > 1:
        calculate_sum_from_args()
    else:
        # Demo mode: show examples
        print("Command-Line Arguments Sum Calculator - Demo Mode")
        print("="*60)
        print("\nThis script calculates the sum of numbers from command-line arguments.")
        print("\nUsage Examples:")
        print("  python Q8.py 10 20 30 40")
        print("  Output: Sum of numbers: 100")
        print()
        print("  python Q8.py 10 20 abc 30")
        print("  Output: Error: Invalid input 'abc'. Please enter only numbers.")
        print()
        print("\nTo test this script, run it from command line with numeric arguments.")
        print("\nSimulating with example values [10, 20, 30, 40]:")
        print("="*60)
        
        # Simulate command-line arguments
        sys.argv = ['Q8.py', '10', '20', '30', '40']
        calculate_sum_from_args()

if __name__ == "__main__":
    main()
