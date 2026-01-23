"""
Assignment 4 - Question 3
It must contain at least one digit.
"""

# Solution for Question 3

import re

def validate_password_digit(password):
    """
    Validate password - must contain at least one digit.
    
    Args:
        password: Password string to validate
    
    Returns:
        tuple: (bool, str) - (has_digit, message)
    """
    # Check if password contains at least one digit
    if re.search(r'\d', password):
        # Count digits
        digits = re.findall(r'\d', password)
        return True, f"Password contains {len(digits)} digit(s): {', '.join(digits)}"
    else:
        return False, "Password must contain at least one digit"

def main():
    """Main function for Question 3"""
    print("Password Digit Validator")
    print("="*60)
    print("Rule: Password must contain at least one digit.")
    print("="*60)
    
    # Test cases
    test_passwords = [
        "Password123",
        "NoDigitsHere",
        "Test1",
        "abcdefgh",
        "Pass9Word8",
        "OnlyLetters"
    ]
    
    print("\nTest Results:")
    for pwd in test_passwords:
        has_digit, message = validate_password_digit(pwd)
        status = "VALID" if has_digit else "INVALID"
        print(f"\n  '{pwd}'")
        print(f"    Status: {status}")
        print(f"    {message}")
    
    # Interactive testing
    print("\n" + "="*60)
    user_pwd = input("\nEnter a password to test: ")
    has_digit, message = validate_password_digit(user_pwd)
    
    if has_digit:
        print(f"✓ {message}")
    else:
        print(f"✗ {message}")

if __name__ == "__main__":
    main()
