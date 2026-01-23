"""
Assignment 1 - Question 4
DesignandimplementaPythonprogramfortwoapproachesforcheckingwhether L2,L3 agivenstringisapalindromeusingtwoseparatefunctions. The first function should use a for loop to determine whether the given string is a palindrome. It should ignore only case differences (for example, “Madam” and “madam”shouldbetreatedasthesame). The second function should use the two-pointer technique to check whether a string is a palindrome. This function should ignore case, spaces, and punctuation sothatcompletesentencessuchas“Aman,aplan,acanal:Panama”canbecorrectly identifiedaspalindromes. Finally,callbothfunctionsinthemainprogramusingtheuserinputanddisplaythe resultsfrombothapproachesforcomparison. Input: Astringenteredbytheuser(e.g.,“Madam”) Output:Displaytheresultsfrombothpalindrome-checkingfunctions.Forexample: For-loop Check: Palindrome, Two-pointer Check: Palindrome
"""

# Solution for Question 4

def is_palindrome_for_loop(s):
    """
    Check if a string is a palindrome using a for loop.
    Ignores case differences only.
    
    Args:
        s: Input string
    
    Returns:
        bool: True if palindrome, False otherwise
    """
    # Convert to lowercase for case-insensitive comparison
    s = s.lower()
    length = len(s)
    
    # Check if characters match from both ends
    for i in range(length // 2):
        if s[i] != s[length - 1 - i]:
            return False
    
    return True

def is_palindrome_two_pointer(s):
    """
    Check if a string is a palindrome using two-pointer technique.
    Ignores case, spaces, and punctuation.
    
    Args:
        s: Input string
    
    Returns:
        bool: True if palindrome, False otherwise
    """
    # Convert to lowercase
    s = s.lower()
    
    # Initialize two pointers
    left = 0
    right = len(s) - 1
    
    while left < right:
        # Skip non-alphanumeric characters from left
        while left < right and not s[left].isalnum():
            left += 1
        
        # Skip non-alphanumeric characters from right
        while left < right and not s[right].isalnum():
            right -= 1
        
        # Compare characters
        if s[left] != s[right]:
            return False
        
        left += 1
        right -= 1
    
    return True

def main():
    """Main function for Question 4"""
    # Get input from user
    text = input("Enter a string to check for palindrome: ")
    
    # Check using both methods
    result_for_loop = is_palindrome_for_loop(text)
    result_two_pointer = is_palindrome_two_pointer(text)
    
    # Display results
    print(f"\nInput: {text}")
    print(f"For-loop Check: {'Palindrome' if result_for_loop else 'Not a Palindrome'}")
    print(f"Two-pointer Check: {'Palindrome' if result_two_pointer else 'Not a Palindrome'}")
    
    # Additional test cases for demonstration
    print("\n" + "="*60)
    print("Additional test cases:")
    test_cases = ["Madam", "A man, a plan, a canal: Panama", "hello", "racecar"]
    
    for test in test_cases:
        r1 = is_palindrome_for_loop(test)
        r2 = is_palindrome_two_pointer(test)
        print(f"\n'{test}'")
        print(f"  For-loop: {'Palindrome' if r1 else 'Not a Palindrome'}")
        print(f"  Two-pointer: {'Palindrome' if r2 else 'Not a Palindrome'}")

if __name__ == "__main__":
    main()
