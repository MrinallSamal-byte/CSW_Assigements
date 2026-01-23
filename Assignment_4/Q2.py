import re

def verify_passwd(s):
    length_check = len(s) >= 8
    has_digit = bool(re.search(r'\d', s))
    has_letter = bool(re.search(r'[a-zA-Z]', s))
    has_special = bool(re.search(r'[@#$%^&*!]', s))
    valid_chars = bool(re.match(r'^[a-zA-Z0-9@#$%^&*!]+$', s))
    
    return length_check and has_digit and has_letter and has_special and valid_chars

passwords = ["Pass@123", "short", "NoSpecial1", "NoDigit@"]
for pwd in passwords:
    print(f"{pwd}: {verify_passwd(pwd)}")
