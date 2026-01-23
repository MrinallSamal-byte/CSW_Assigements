"""
Assignment 7 - Question 1
Randomly selects 100 letters from 'a' to 'z' using random.choice()
"""

# Solution for Question 1

def main():
    """Main function for Question 1"""
    import random
    import string
    
    # Randomly select 100 letters from 'a' to 'z'
    letters = [random.choice(string.ascii_lowercase) for _ in range(100)]
    
    print("Randomly selected 100 letters:")
    print(''.join(letters))
    print("\nList representation:")
    print(letters)
    
    return letters

if __name__ == "__main__":
    main()
