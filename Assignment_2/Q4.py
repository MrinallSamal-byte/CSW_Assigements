matrix1 = []
matrix2 = []

print("Enter Matrix 1 (2x2):")
for i in range(2):
    row = list(map(int, input(f"Row {i+1}: ").split()))
    matrix1.append(row)

print("Enter Matrix 2 (2x2):")
for i in range(2):
    row = list(map(int, input(f"Row {i+1}: ").split()))
    matrix2.append(row)

matrix_sum = [[matrix1[i][j] + matrix2[i][j] for j in range(2)] for i in range(2)]
print(f"Sum:\n{matrix_sum}")

matrix_product = [[sum(matrix1[i][k] * matrix2[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
print(f"Product:\n{matrix_product}")

sorted_matrix = sorted(matrix_product, key=lambda row: sum(row))
print(f"Sorted by row sum:\n{sorted_matrix}")
