import random

spins = [random.randint(1, 6) for _ in range(2000)]
counts = {i: spins.count(i) for i in range(1, 7)}

print("Segment Counts:")
for segment, count in counts.items():
    print(f"Segment {segment}: {count} times, Probability: {count/2000:.4f}")

max_segment = max(counts, key=counts.get)
min_segment = min(counts, key=counts.get)

print(f"Highest appearance: Segment {max_segment}")
print(f"Lowest appearance: Segment {min_segment}")
