import random
import string

strings = [''.join(random.choice(string.ascii_lowercase) for _ in range(8)) for _ in range(10)]
for s in strings:
    print(s)
