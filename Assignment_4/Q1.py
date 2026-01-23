"""
Assignment 4 - Question 1
The password must be at least 8 characters long.
"""

# Solution for Question 1

import re

def validate_password(password):
    """
    Validate password - must be at least 8 characters long.
    
    Args:
        password: Password string to validate
    
    Returns:
        bool: True if valid, False otherwise
    """
    # Check if password is at least 8 characters long
    if len(password) >= 8:
        return True
    return False

def main():
    """Main function for Question 1"""
    print("Password Length Validator")
    print("="*60)
    print("Rule: The password must be at least 8 characters long.")
    print("="*60)
    
    # Test cases
    test_passwords = [
        "short",
        "exactly8",
        "verylongpassword123",
        "abc",
        "12345678"
    ]
    
    print("\nTest Results:")
    for pwd in test_passwords:
        result = validate_password(pwd)
        status = "VALID" if result else "INVALID"
        print(f"  '{pwd:20s}' (length={len(pwd):2d}) → {status}")
    
    # Interactive testing
    print("\n" + "="*60)
    user_pwd = input("\nEnter a password to test: ")
    is_valid = validate_password(user_pwd)
    
    if is_valid:
        print(f"✓ Password is VALID (length: {len(user_pwd)} characters)")
    else:
        print(f"✗ Password is INVALID (length: {len(user_pwd)} characters)")
        print(f"  Minimum required: 8 characters")

if __name__ == "__main__":
    main()
