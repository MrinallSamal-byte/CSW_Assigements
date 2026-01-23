import re

def find_repeated_letters(s):
    pattern = r'(.)\1+'
    for m in re.finditer(pattern, s):
        print(f"Repeated sequence: {m.group(0)}, Character: {m.group(1)}, Span: {m.span()}")

text = "hello worrld, goood morning!!!"
find_repeated_letters(text)
