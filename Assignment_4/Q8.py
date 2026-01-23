import re

def extract_date_parts(s):
    pattern = r'(\d{2})-(\d{2})-(\d{4})'
    m = re.search(pattern, s)
    if m:
        return (m.group(0), m.group(1), m.group(2), m.group(3), m.span(), m.lastindex)
    return None

text = "Backup 05-11-2025 complete"
result = extract_date_parts(text)
print(result)
