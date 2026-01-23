import numpy as np

arr = np.linspace(0, np.pi, 10)

sin_vals = np.sin(arr)
cos_vals = np.cos(arr)
sqrt_vals = np.sqrt(arr)

print("Original array:", arr)
print("Sine values:", sin_vals)
print("Cosine values:", cos_vals)
print("Square root values:", sqrt_vals)
