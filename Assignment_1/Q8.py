def validate_password(password):
    errors = []
    if len(password) < 8:
        errors.append("Password must be at least 8 characters")
    if not any(c.isupper() for c in password):
        errors.append("Password must contain at least one uppercase letter")
    if not any(c.islower() for c in password):
        errors.append("Password must contain at least one lowercase letter")
    if not any(c.isdigit() for c in password):
        errors.append("Password must contain at least one digit")
    if not any(c in "!@#$%" for c in password):
        errors.append("Password must contain at least one special character (!@#$%)")
    if any(c.isspace() for c in password):
        errors.append("Password must not contain whitespace")
    
    if errors:
        return False, errors
    return True, []

password = input("Enter a password: ")
valid, errors = validate_password(password)
if valid:
    print("Password is valid")
else:
    print("Password is invalid:")
    for error in errors:
        print(f"  - {error}")
