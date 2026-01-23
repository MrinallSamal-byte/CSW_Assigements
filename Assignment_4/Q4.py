"""
Assignment 4 - Question 4
Using re.search, find the first substring of two-or-more digits in a target string and L1, L2 print the matched text and its span (start,end) using the match object. Example Input: "1 set of 23 owls, 999 doves." Expected output printed: "23" found at (9, 11) (Use pattern \d{2,} and m.group() + m.span()).
"""

# Solution for Question 4

import re

def find_two_or_more_digits(text):
    """
    Find the first substring of two or more digits in a string.
    
    Args:
        text: Input string to search
    
    Returns:
        tuple or None: (matched_text, span) or None if not found
    """
    # Pattern: two or more digits
    pattern = r'\d{2,}'
    
    match = re.search(pattern, text)
    
    if match:
        matched_text = match.group()
        span = match.span()
        return matched_text, span
    else:
        return None

def main():
    """Main function for Question 4"""
    print("Find Two or More Consecutive Digits")
    print("="*60)
    
    # Example from question
    example_text = "1 set of 23 owls, 999 doves."
    
    print(f"\nExample Input: \"{example_text}\"")
    
    result = find_two_or_more_digits(example_text)
    
    if result:
        matched_text, span = result
        print(f"Expected output: \"{matched_text}\" found at {span}")
    
    # Additional test cases
    print("\n" + "="*60)
    print("Additional Test Cases:")
    print("="*60)
    
    test_cases = [
        "Room 42 has 100 chairs",
        "Single digits: 1 2 3 4 5",
        "The year 2025 is special",
        "Code: ABC123XYZ456",
        "No multi-digits here: 1 2 3"
    ]
    
    for text in test_cases:
        print(f"\nInput: \"{text}\"")
        result = find_two_or_more_digits(text)
        
        if result:
            matched_text, span = result
            print(f"  Found: \"{matched_text}\" at position {span}")
        else:
            print(f"  No match found")

if __name__ == "__main__":
    main()
