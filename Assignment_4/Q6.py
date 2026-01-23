import re

pattern = r'^[a-z]+\d+$'

test_strings = ["abc123", "a1b2", "ABC123", "xyz999"]
for s in test_strings:
    match = bool(re.match(pattern, s))
    print(f"{s}: {'pass' if match else 'fail'}")
