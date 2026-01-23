import re

def check_word(word):
    pattern = r'^c[aeiou][bcdfghjklmnpqrstvwxyz]$'
    return bool(re.match(pattern, word, re.IGNORECASE))

words = ["cat", "cit", "cot", "cut", "caa"]
for word in words:
    print(f"{word}: {check_word(word)}")
