"""
Assignment 2 - Question 6
WriteaPythonfunctionthattakesadictionarywhere: L2,L3 • Thevaluescanbeeitheralistoratupleofintegers. • Ifthevalueisalist,findthesumofallprimenumbersinthatlist. • Ifthevalueisatuple,findtheproductofalloddnumbersinthattuple. The function should return a new dictionary where the keys remain the same, but thevaluesarereplacedwiththecomputedresultsaccordingtotheaboverules. Input: Adictionarycontaininglistsortuplesofintegers. (e.g.,data = {”A”: [2, 3, 4, 5, 10], ”B”: (1, 2, 3, 4, 5), ”C”: [7, 8, 9], ”D”: (6, 7,
"""

# Solution for Question 6

def is_prime(n):
    """Check if a number is prime."""
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def sum_of_primes(lst):
    """Find sum of all prime numbers in a list."""
    return sum(num for num in lst if is_prime(num))

def product_of_odds(tpl):
    """Find product of all odd numbers in a tuple."""
    product = 1
    has_odd = False
    for num in tpl:
        if num % 2 != 0:  # If odd
            product *= num
            has_odd = True
    return product if has_odd else 0

def process_data(data):
    """
    Process dictionary based on value types.
    
    Args:
        data: Dictionary with lists or tuples as values
    
    Returns:
        dict: New dictionary with computed results
    """
    result = {}
    
    for key, value in data.items():
        if isinstance(value, list):
            # For list: sum of prime numbers
            result[key] = sum_of_primes(value)
        elif isinstance(value, tuple):
            # For tuple: product of odd numbers
            result[key] = product_of_odds(value)
    
    return result

def main():
    """Main function for Question 6"""
    print("Dictionary Processing - Lists and Tuples")
    print("="*60)
    
    # Example data
    data = {
        "A": [2, 3, 4, 5, 10],
        "B": (1, 2, 3, 4, 5),
        "C": [7, 8, 9],
        "D": (6, 7, 8)
    }
    
    print("\nInput Data:")
    for key, value in data.items():
        data_type = "list" if isinstance(value, list) else "tuple"
        print(f"  {key}: {value} ({data_type})")
    
    # Process the data
    result = process_data(data)
    
    # Display results with explanation
    print("\n" + "="*60)
    print("RESULTS")
    print("="*60)
    
    for key, value in data.items():
        if isinstance(value, list):
            primes = [num for num in value if is_prime(num)]
            print(f"\n{key}: {value} (list)")
            print(f"  Prime numbers: {primes}")
            print(f"  Sum of primes: {result[key]}")
        elif isinstance(value, tuple):
            odds = [num for num in value if num % 2 != 0]
            print(f"\n{key}: {value} (tuple)")
            print(f"  Odd numbers: {odds}")
            print(f"  Product of odds: {result[key]}")
    
    print("\n" + "="*60)
    print("Final Result Dictionary:")
    print("="*60)
    print(result)

if __name__ == "__main__":
    main()
