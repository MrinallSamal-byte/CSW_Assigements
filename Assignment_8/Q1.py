import numpy as np

v1 = np.random.randint(1, 100, size=20)
print(f"Array: {v1}")

max_val = np.max(v1)
min_val = np.min(v1)
print(f"Max: {max_val}, Min: {min_val}")

between = np.sum((v1 > min_val) & (v1 < max_val))
print(f"Elements between max and min: {between}")
