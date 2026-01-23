import numpy as np

size = int(input("Enter matrix size: "))
matrix = np.random.randint(1, 100, size=(size, size))
hidden = np.random.randint(1, 100, size=size)

print(f"Matrix:\n{matrix}")

trials = []
for i in range(size):
    count = 0
    while True:
        count += 1
        guess = int(input(f"Guess number for row {i}: "))
        if guess == hidden[i]:
            trials.append(count)
            print(f"Correct! Took {count} trials")
            break
        else:
            print("Wrong, try again")

print(f"Trials per row: {trials}")
