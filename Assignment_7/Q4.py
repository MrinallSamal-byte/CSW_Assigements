import random

digits = [random.randint(0, 9) for _ in range(5000)]
frequency = {i: digits.count(i) for i in range(10)}

print("Digit Frequency Table:")
for digit, count in frequency.items():
    ratio = count / 500
    print(f"Digit {digit}: {count} times, Ratio: {ratio:.2f}")
