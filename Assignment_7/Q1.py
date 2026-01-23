import random

results = [random.choice(["H", "T"]) for _ in range(1000)]
heads = results.count("H")
tails = results.count("T")

print(f"Heads: {heads}, Probability: {heads/1000:.3f}")
print(f"Tails: {tails}, Probability: {tails/1000:.3f}")
