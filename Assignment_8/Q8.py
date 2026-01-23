import numpy as np

def generate_matrix():
    matrix = np.zeros((4, 5))
    for i in range(4):
        matrix[i] = np.random.randint(i+1, i+10, size=5)
    return matrix

matrix = generate_matrix()
print(f"Matrix:\n{matrix}")

row_means = np.mean(matrix, axis=1)
col_means = np.mean(matrix, axis=0)
row_stds = np.std(matrix, axis=1)
col_stds = np.std(matrix, axis=0)

result = {
    "mean": "row-wise" if np.mean(row_means) > np.mean(col_means) else "column-wise",
    "std": "row-wise" if np.mean(row_stds) > np.mean(col_stds) else "column-wise"
}

print(result)
