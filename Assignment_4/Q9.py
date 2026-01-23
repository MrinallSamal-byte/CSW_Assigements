"""
Assignment 4 - Question 9
Write a small function that uses re.search to locate the first substring that is an L2, L3 uppercase letter followed somewhere after it by a digit (the digit does not need to be immediately adjacent). Return the matched substring of the uppercase letter (i.e., group(0) or appropriate capture) and position. Use a concise pattern that uses .* and capture the uppercase letter as a group. Example: "a B blah 9" → match uppercase B, and its index. .
"""

# Solution for Question 9

import re

def find_uppercase_before_digit(s):
    """
    Find first uppercase letter followed somewhere after by a digit.
    
    Args:
        s: String to search
    
    Returns:
        tuple or None: (uppercase_letter, position) or None
    """
    # Pattern: Capture uppercase letter, followed by anything, then a digit
    pattern = r'([A-Z]).*\d'
    
    match = re.search(pattern, s)
    
    if match:
        uppercase_letter = match.group(1)  # Captured uppercase letter
        position = match.start(1)          # Position of the uppercase letter
        return (uppercase_letter, position)
    else:
        return None

def main():
    """Main function for Question 9"""
    print("Find Uppercase Letter Followed by Digit")
    print("="*60)
    print("Pattern: Uppercase letter followed somewhere after by a digit")
    print("="*60)
    
    # Example from question
    example_text = "a B blah 9"
    
    print(f"\nExample Input: \"{example_text}\"")
    
    result = find_uppercase_before_digit(example_text)
    
    if result:
        letter, position = result
        print(f"  Found: Uppercase letter '{letter}' at index {position}")
    else:
        print(f"  No match found")
    
    # Additional test cases
    print("\n" + "="*60)
    print("Additional Test Cases:")
    print("="*60)
    
    test_cases = [
        "Test A string with 5 numbers",
        "lowercase only with 123",
        "XYZ and then 789",
        "Multiple U letters T and 3 digits 4",
        "No digit after UPPERCASE",
        "First digit 5 then Letter Z"
    ]
    
    for text in test_cases:
        print(f"\nInput: \"{text}\"")
        result = find_uppercase_before_digit(text)
        
        if result:
            letter, position = result
            print(f"  Found: Uppercase '{letter}' at position {position}")
        else:
            print(f"  No match found")
    
    # Show pattern explanation
    print("\n" + "="*60)
    print("Pattern Explanation:")
    print("="*60)
    print("  ([A-Z])  : Capture one uppercase letter")
    print("  .*       : Match any characters (zero or more)")
    print("  \\d       : Match a digit")
    print("\nThe pattern finds the first uppercase letter that has")
    print("a digit somewhere after it (not necessarily adjacent)")

if __name__ == "__main__":
    main()
