"""
Assignment 4 - Question 10
Write a Python function find_repeated_letters(s) that finds all occurrences L2, L3 where the same letter appears twice or more in a row (like aa, bbb, zzzz). Use:  a capturing group for the letter: (.)  a quantifier referencing the same letter: \1+  re.finditer() to retrieve all match objects  For each match object, print: o the repeated sequence (group(0)) o the repeated character (group(1)) o the span (span()) -END-
"""

# Solution for Question 10

import re

def find_repeated_letters(s):
    """
    Find all occurrences where the same letter appears twice or more in a row.
    
    Args:
        s: String to search
    
    Returns:
        list: List of tuples (repeated_sequence, repeated_char, span)
    """
    # Pattern: (.) captures any character, \1+ matches one or more of the same character
    pattern = r'(.)\1+'
    
    results = []
    
    # Use finditer to get all match objects
    for match in re.finditer(pattern, s):
        repeated_sequence = match.group(0)  # Full repeated sequence (e.g., "aaa")
        repeated_char = match.group(1)      # The repeated character (e.g., "a")
        span = match.span()                 # Position tuple
        
        results.append((repeated_sequence, repeated_char, span))
    
    return results

def main():
    """Main function for Question 10"""
    print("Find Repeated Letters")
    print("="*60)
    print("Pattern: (.)\\1+")
    print("Finds: Same letter appearing twice or more in a row")
    print("="*60)
    
    # Test cases
    test_strings = [
        "hello",
        "Mississippi",
        "aabbccdd",
        "bookkeeper",
        "zzzz",
        "abcdefg",  # No repeated letters
        "Programming",
        "SuccesssssFULLL"
    ]
    
    for text in test_strings:
        print(f"\nInput: \"{text}\"")
        results = find_repeated_letters(text)
        
        if results:
            print(f"  Found {len(results)} repeated letter sequence(s):")
            for repeated_seq, repeated_char, span in results:
                print(f"    - Sequence: '{repeated_seq}'")
                print(f"      Character: '{repeated_char}'")
                print(f"      Span: {span}")
        else:
            print(f"  No repeated letters found")
    
    # Pattern explanation
    print("\n" + "="*60)
    print("Pattern Explanation:")
    print("="*60)
    print("  (.)   : Capturing group - matches any single character")
    print("  \\1    : Back-reference to group 1 (the captured character)")
    print("  +     : One or more times")
    print("\nSo (.)\\1+ matches a character followed by one or more")
    print("occurrences of the same character (e.g., aa, bbb, zzzz)")

if __name__ == "__main__":
    main()
