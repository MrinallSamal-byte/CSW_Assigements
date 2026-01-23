"""
Assignment 1 - Question 8
Design and implement a Python function named validate password(password) L2,L3 that checks whether a given password meets specific security requirements. The functionshouldvalidatethepasswordbasedonthefollowingrules: • Thepasswordmustcontainatleast8characters. • Itmustincludeatleastoneuppercaseletter(A–Z). • Itmustincludeatleastonelowercaseletter(a–z). • Itmustincludeatleastonedigit(0–9). • Itmustincludeatleastonespecialcharacterfromtheset!@#$%andnowhite- spaces. Thefunctionshouldreturn: • Trueifthepasswordsatisfiesalltheaboveconditions. • False,alongwithalistofspecificerrormessages,ifoneormorerulesarevio- lated. Input: Astringrepresentingthepasswordenteredbytheuser(e.g.,“Pass@123”). Output:Displaywhetherthepasswordisvalidorinvalid,andifinvalid,listthevio- latedrules.
"""

# Solution for Question 8

def validate_password(password):
    """
    Validate a password based on security requirements.
    
    Args:
        password: Password string to validate
    
    Returns:
        tuple: (bool, list) - (True if valid, list of error messages)
    """
    errors = []
    
    # Check minimum length
    if len(password) < 8:
        errors.append("Password must contain at least 8 characters")
    
    # Check for uppercase letter
    if not any(c.isupper() for c in password):
        errors.append("Password must include at least one uppercase letter (A-Z)")
    
    # Check for lowercase letter
    if not any(c.islower() for c in password):
        errors.append("Password must include at least one lowercase letter (a-z)")
    
    # Check for digit
    if not any(c.isdigit() for c in password):
        errors.append("Password must include at least one digit (0-9)")
    
    # Check for special character
    special_chars = "!@#$%"
    if not any(c in special_chars for c in password):
        errors.append(f"Password must include at least one special character from {special_chars}")
    
    # Check for whitespace
    if any(c.isspace() for c in password):
        errors.append("Password must not contain whitespace characters")
    
    # Return validation result
    if errors:
        return False, errors
    else:
        return True, []

def main():
    """Main function for Question 8"""
    # Get password from user
    password = input("Enter a password to validate: ")
    
    # Validate the password
    is_valid, errors = validate_password(password)
    
    # Display results
    print("\n" + "="*60)
    print("PASSWORD VALIDATION RESULTS")
    print("="*60)
    print(f"Password: {password}")
    
    if is_valid:
        print("\n✓ Password is VALID!")
        print("All security requirements are met.")
    else:
        print("\n✗ Password is INVALID!")
        print("\nViolated rules:")
        for i, error in enumerate(errors, 1):
            print(f"  {i}. {error}")
    
    # Show requirements
    print("\n" + "="*60)
    print("PASSWORD REQUIREMENTS:")
    print("="*60)
    print("• At least 8 characters")
    print("• At least one uppercase letter (A-Z)")
    print("• At least one lowercase letter (a-z)")
    print("• At least one digit (0-9)")
    print("• At least one special character from: ! @ # $ %")
    print("• No whitespace characters")

if __name__ == "__main__":
    main()
