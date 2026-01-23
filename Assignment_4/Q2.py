"""
Assignment 4 - Question 2
It may contain letters, digits, or the special characters: @ # $ % ^ & * !
"""

# Solution for Question 2

import re

def validate_password_characters(password):
    """
    Validate password characters - may contain letters, digits, 
    or special characters: @ # $ % ^ & * !
    
    Args:
        password: Password string to validate
    
    Returns:
        tuple: (bool, str) - (is_valid, message)
    """
    # Pattern: only letters, digits, and specified special characters
    pattern = r'^[a-zA-Z0-9@#$%^&*!]+$'
    
    if re.match(pattern, password):
        return True, "Password contains only allowed characters"
    else:
        # Find invalid characters
        invalid_chars = set()
        for char in password:
            if not re.match(r'[a-zA-Z0-9@#$%^&*!]', char):
                invalid_chars.add(char)
        
        return False, f"Password contains invalid characters: {', '.join(invalid_chars)}"

def main():
    """Main function for Question 2"""
    print("Password Character Validator")
    print("="*60)
    print("Rule: May contain letters, digits, or special characters: @ # $ % ^ & * !")
    print("="*60)
    
    # Test cases
    test_passwords = [
        "ValidPass123!",
        "test@#$%",
        "Bad-Password",  # Contains hyphen (invalid)
        "Space Pass",    # Contains space (invalid)
        "Good&Pass*",
        "invalid~char",  # Contains tilde (invalid)
    ]
    
    print("\nTest Results:")
    for pwd in test_passwords:
        is_valid, message = validate_password_characters(pwd)
        status = "VALID" if is_valid else "INVALID"
        print(f"\n  '{pwd}'")
        print(f"    Status: {status}")
        print(f"    {message}")
    
    # Interactive testing
    print("\n" + "="*60)
    user_pwd = input("\nEnter a password to test: ")
    is_valid, message = validate_password_characters(user_pwd)
    
    if is_valid:
        print(f"✓ {message}")
    else:
        print(f"✗ {message}")

if __name__ == "__main__":
    main()
