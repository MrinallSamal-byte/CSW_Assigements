"""
Assignment 4 - Question 6
Write a regex that matches any string that begins with one or more lowercase letters (a–z), L1, L2 followed by one or more digits (0–9), and nothing else (^...$). Provide a short Python snippet to test several example strings and list which pass. Examples: abc123 → pass, a1b2 → fail, ABC123 → fail (uppercase not allowed by pattern).
"""

# Solution for Question 6

import re

def matches_lowercase_then_digits(text):
    """
    Check if string begins with one or more lowercase letters (a-z),
    followed by one or more digits (0-9), and nothing else.
    
    Args:
        text: String to check
    
    Returns:
        bool: True if matches pattern, False otherwise
    """
    # Pattern: ^[a-z]+[0-9]+$
    # ^ = start of string
    # [a-z]+ = one or more lowercase letters
    # [0-9]+ = one or more digits
    # $ = end of string
    pattern = r'^[a-z]+[0-9]+$'
    
    if re.match(pattern, text):
        return True
    return False

def main():
    """Main function for Question 6"""
    print("Regex Pattern: Lowercase Letters + Digits")
    print("="*60)
    print("Pattern: ^[a-z]+[0-9]+$")
    print("Rule: Begins with one or more lowercase letters, followed by digits only")
    print("="*60)
    
    # Test cases from question
    test_strings = [
        ("abc123", True),   # pass
        ("a1b2", False),    # fail (mixed)
        ("ABC123", False),  # fail (uppercase)
        ("test99", True),   # pass
        ("hello", False),   # fail (no digits)
        ("123abc", False),  # fail (starts with digits)
        ("abc", False),     # fail (no digits)
        ("xyz789", True),   # pass
        ("Test123", False), # fail (uppercase letter)
        ("a1", True),       # pass (minimal case)
    ]
    
    print("\nTest Results:")
    for text, expected in test_strings:
        result = matches_lowercase_then_digits(text)
        status = "✓" if result == expected else "✗"
        match_str = "PASS" if result else "FAIL"
        print(f"  {status} '{text:15s}' → {match_str:5s} (expected: {'PASS' if expected else 'FAIL'})")
    
    # Show pattern breakdown
    print("\n" + "="*60)
    print("Pattern Breakdown:")
    print("="*60)
    print("  ^        : Start of string (must match from beginning)")
    print("  [a-z]+   : One or more lowercase letters")
    print("  [0-9]+   : One or more digits")
    print("  $        : End of string (must match until end)")
    
    # Interactive testing
    print("\n" + "="*60)
    user_text = input("\nEnter a string to test: ")
    result = matches_lowercase_then_digits(user_text)
    
    if result:
        print(f"✓ '{user_text}' PASSES the pattern!")
    else:
        print(f"✗ '{user_text}' FAILS the pattern.")

if __name__ == "__main__":
    main()
