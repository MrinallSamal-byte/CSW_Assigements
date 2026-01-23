paragraph = input("Enter a paragraph: ")

cleaned = ' '.join(paragraph.split())
title_cased = cleaned.title()

vowel_counts = {}
for vowel in "AEIOU":
    count = sum(1 for c in title_cased.upper() if c == vowel)
    vowel_counts[vowel] = count

print(f"Processed Text: {title_cased}")
print(f"Vowel Counts: A: {vowel_counts['A']}, E: {vowel_counts['E']}, I: {vowel_counts['I']}, O: {vowel_counts['O']}, U: {vowel_counts['U']}")
