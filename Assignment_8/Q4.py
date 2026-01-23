import numpy as np

temperatures = np.array([28, 32, 36, 38, 34, 29, 37, 35, 33, 31, 39, 27, 35, 36])

heatwave_mask = temperatures >= 35
print(f"Heat-wave days: {temperatures[heatwave_mask]}")
print(f"Heat-wave day count: {np.sum(heatwave_mask)}")

temperatures[temperatures < 30] = 30
print(f"After replacing < 30: {temperatures}")

comfortable_mask = (temperatures >= 30) & (temperatures <= 34)
print(f"Comfortable days: {temperatures[comfortable_mask]}")

temperatures[heatwave_mask] += 2
print(f"After correction: {temperatures}")
