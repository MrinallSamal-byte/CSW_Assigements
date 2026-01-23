"""
Assignment 4 - Question 5
Write a function that, given a word, returns True if it matches the pattern: starts with L1, L2 c, then a vowel (a,e,i,o,u), then any single consonant, using appropriate character sets and ranges. For example cat, cit, cot, cut should match; caa should not (because third char must be consonant).
"""

# Solution for Question 5

import re

def matches_c_vowel_consonant_pattern(word):
    """
    Check if word matches pattern: starts with 'c', then a vowel, then any consonant.
    
    Args:
        word: Word to check
    
    Returns:
        bool: True if matches pattern, False otherwise
    """
    # Pattern: c + vowel + consonant (exactly 3 characters)
    # Consonant pattern: any letter that's not a vowel
    pattern = r'^c[aeiou][^aeiou]$'
    
    if re.match(pattern, word.lower()):
        return True
    return False

def main():
    """Main function for Question 5"""
    print("Word Pattern Matcher: c + vowel + consonant")
    print("="*60)
    print("Pattern: Starts with 'c', then a vowel (a,e,i,o,u), then any single consonant")
    print("="*60)
    
    # Test cases from question
    test_words = [
        ("cat", True),   # should match
        ("cit", True),   # should match
        ("cot", True),   # should match
        ("cut", True),   # should match
        ("caa", False),  # should not match (third char must be consonant)
        ("cab", True),   # should match
        ("dog", False),  # doesn't start with c
        ("car", True),   # should match
        ("cae", False),  # third char is vowel
        ("c", False),    # too short
    ]
    
    print("\nTest Results:")
    for word, expected in test_words:
        result = matches_c_vowel_consonant_pattern(word)
        status = "✓" if result == expected else "✗"
        match_str = "MATCH" if result else "NO MATCH"
        print(f"  {status} '{word:10s}' → {match_str:10s} (expected: {'MATCH' if expected else 'NO MATCH'})")
    
    # Interactive testing
    print("\n" + "="*60)
    user_word = input("\nEnter a word to test: ")
    result = matches_c_vowel_consonant_pattern(user_word)
    
    if result:
        print(f"✓ '{user_word}' MATCHES the pattern!")
    else:
        print(f"✗ '{user_word}' does NOT match the pattern.")

if __name__ == "__main__":
    main()
