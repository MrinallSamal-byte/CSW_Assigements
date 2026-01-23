numbers = [4, 2, 7, 4, 2, 4, 9, 7, 9, 9]

unique = {x for x in numbers}
print(f"Unique numbers: {unique}")

frequency = {x: numbers.count(x) for x in unique}
print(f"Frequency: {frequency}")

sorted_by_freq = sorted(frequency.items(), key=lambda x: x[1], reverse=True)
print(f"Sorted by frequency: {sorted_by_freq}")
