import re

text = "a B blah 9"
m = re.search(r'([A-Z]).*\d', text)
if m:
    print(f"Matched uppercase letter: {m.group(1)} at index {m.start(1)}")
