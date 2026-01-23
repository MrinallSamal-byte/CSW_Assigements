import numpy as np
import time
import random

start = time.time()
np_array = np.random.rand(1000, 1000)
np_time = time.time() - start

start = time.time()
py_array = [[random.random() for _ in range(1000)] for _ in range(1000)]
py_time = time.time() - start

print(f"NumPy time: {np_time:.4f} seconds")
print(f"Python time: {py_time:.4f} seconds")
print(f"NumPy is {'faster' if np_time < py_time else 'slower'}")
