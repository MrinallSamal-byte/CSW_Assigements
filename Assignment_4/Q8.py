"""
Assignment 4 - Question 8
Write extract_date_parts(s) that uses a regex with three groups to parse a date of L2, L3 form DD-MM-YYYY (digits). If found, return a tuple: (whole_match, day, month, year, span_of_whole_match, lastindex). Use re.search and the match object's methods (group(0), group(1), group(2), group(3), span(), lastindex) to build the tuple.Example: input "Backup 05-11-2025 complete" → output ('05-11-2025', '05', '11', '2025', (7,17), 3)
"""

# Solution for Question 8

import re

def extract_date_parts(s):
    """
    Extract date parts from a string in DD-MM-YYYY format.
    
    Args:
        s: String containing a date
    
    Returns:
        tuple or None: (whole_match, day, month, year, span, lastindex) or None
    """
    # Pattern: DD-MM-YYYY (with three capturing groups)
    pattern = r'(\d{2})-(\d{2})-(\d{4})'
    
    match = re.search(pattern, s)
    
    if match:
        whole_match = match.group(0)  # Entire match
        day = match.group(1)          # First group
        month = match.group(2)        # Second group
        year = match.group(3)         # Third group
        span = match.span()           # Position tuple
        lastindex = match.lastindex   # Index of last matched group
        
        return (whole_match, day, month, year, span, lastindex)
    else:
        return None

def main():
    """Main function for Question 8"""
    print("Date Part Extractor (DD-MM-YYYY)")
    print("="*60)
    
    # Example from question
    example_text = "Backup 05-11-2025 complete"
    
    print(f"\nExample Input: \"{example_text}\"")
    
    result = extract_date_parts(example_text)
    
    if result:
        whole_match, day, month, year, span, lastindex = result
        print(f"\nExtracted parts:")
        print(f"  Whole match : '{whole_match}'")
        print(f"  Day         : '{day}'")
        print(f"  Month       : '{month}'")
        print(f"  Year        : '{year}'")
        print(f"  Span        : {span}")
        print(f"  Last index  : {lastindex}")
        
        print(f"\nReturned tuple: {result}")
    
    # Additional test cases
    print("\n" + "="*60)
    print("Additional Test Cases:")
    print("="*60)
    
    test_cases = [
        "Meeting on 15-03-2024 at 3pm",
        "Birthday: 25-12-2023",
        "No date in this string",
        "The event is scheduled for 01-01-2025",
        "Date format 2025-11-05 is different"  # Different format, won't match
    ]
    
    for text in test_cases:
        print(f"\nInput: \"{text}\"")
        result = extract_date_parts(text)
        
        if result:
            whole_match, day, month, year, span, lastindex = result
            print(f"  Found: {whole_match} → Day:{day}, Month:{month}, Year:{year}")
            print(f"  Position: {span}, Last group index: {lastindex}")
        else:
            print(f"  No date found in DD-MM-YYYY format")

if __name__ == "__main__":
    main()
