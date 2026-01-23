import string

sentence = input("Enter a sentence: ")
separator = input("Enter a custom separator: ")

words = sentence.translate(str.maketrans('', '', string.punctuation)).split()
sorted_words = sorted(words, reverse=True, key=str.lower)
result = separator.join(sorted_words)
print(result.lower())
