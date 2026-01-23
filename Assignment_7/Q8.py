import random
import string

letters = [random.choice(string.ascii_lowercase) for _ in range(100)]
frequency = {letter: letters.count(letter) for letter in string.ascii_lowercase}

print("Letter Frequency:")
for letter, count in frequency.items():
    if count > 0:
        print(f"{letter}: {count} times, Frequency: {count/100:.2f}")
