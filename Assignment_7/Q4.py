"""
Assignment 7 - Question 4
The segment with the lowest appearance
"""

# Solution for Question 4

def main():
    """Main function for Question 4"""
    import random
    import string
    from collections import Counter
    
    # Generate 100 random letters
    letters = [random.choice(string.ascii_lowercase) for _ in range(100)]
    
    # Count how many times each letter appears
    letter_counts = Counter(letters)
    
    # Find the letter(s) with the lowest appearance
    min_count = min(letter_counts.values())
    lowest_letters = [letter for letter, count in letter_counts.items() if count == min_count]
    
    print("Letter counts:")
    print("-" * 40)
    for letter in sorted(letter_counts.keys()):
        print(f"{letter}: {letter_counts[letter]}")
    
    print("\n" + "=" * 40)
    print(f"Lowest appearance count: {min_count}")
    print(f"Letter(s) with lowest appearance: {', '.join(sorted(lowest_letters))}")
    
    return lowest_letters, min_count

if __name__ == "__main__":
    main()
