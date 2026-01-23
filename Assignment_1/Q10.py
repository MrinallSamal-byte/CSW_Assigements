import string

sentence = input("Enter a sentence: ")

cleaned = sentence.translate(str.maketrans('', '', string.punctuation)).lower()
words = cleaned.split()

word_count = {}
for word in words:
    word_count[word] = word_count.get(word, 0) + 1

sorted_words = sorted(word_count.items())
result = ' '.join([f"{word}: {count}" for word, count in sorted_words])
print(result)
