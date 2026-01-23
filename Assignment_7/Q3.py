import random

sums = [random.randint(1, 6) + random.randint(1, 6) for _ in range(10000)]
counts = {i: sums.count(i) for i in range(2, 13)}

for sum_val, count in counts.items():
    print(f"Sum {sum_val}: {count} times, Probability: {count/10000:.4f}")
