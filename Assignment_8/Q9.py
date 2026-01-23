import numpy as np

array_3d = np.random.rand(10, 10, 10)

normalized = np.zeros_like(array_3d)
for i in range(3):
    mean = np.mean(array_3d, axis=i, keepdims=True)
    std = np.std(array_3d, axis=i, keepdims=True)
    if i == 0:
        normalized = (array_3d - mean) / std

print(f"Shape of normalized array: {normalized.shape}")
print(f"Sample normalized values:\n{normalized[0, 0, :5]}")
