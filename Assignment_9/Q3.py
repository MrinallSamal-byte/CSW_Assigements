import numpy as np

arr = np.array([1, 2, 4, 8, 16])

ln = np.log(arr)
log10 = np.log10(arr)
log2 = np.log2(arr)
exp = np.exp(arr)

print(f"Array: {arr}")
print(f"Natural log: {ln}")
print(f"Base-10 log: {log10}")
print(f"Base-2 log: {log2}")
print(f"Exponential: {exp}")
