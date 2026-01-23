import re

def normalize_phones(s):
    pattern = r'[\+]?(?:0091|91)?\s*[\(\-]?\s*(\d{10})\s*[\)\-]?'
    result = re.sub(pattern, r'+91-\1', s)
    return result

text = "Contact: +91-9876543210, Office: (91) 98765 43210, Home: 0091 9876543210"
normalized = normalize_phones(text)
print(normalized)
