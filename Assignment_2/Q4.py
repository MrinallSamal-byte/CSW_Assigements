"""
Assignment 2 - Question 4
Write a Python program to perform various matrix operations using nested lists. L2,L3 Theprogramshouldperformthefollowingtasks: i. Createtwo2×2matricesusingnestedlists. ii. Computeandprinttheirsumandproduct(matrixmultiplication). iii. Displaybothmatricesandtheirresultsinaproperformattedoutput. iv. Sorttherowsoftheresultantmatrixbasedonthesumofeachrowanddisplay thesortedmatrix. Input: Elementsoftwo2×2matricesenteredbytheuser. Output:Displaythetwoinputmatrices,theirsum,product,andthesortedresultant matrix(basedonrowsums).
"""

# Solution for Question 4

def print_matrix(matrix, title):
    """Print a matrix in formatted way."""
    print(f"\n{title}:")
    for row in matrix:
        print("  ", row)

def matrix_sum(matrix1, matrix2):
    """Calculate sum of two matrices."""
    result = []
    for i in range(len(matrix1)):
        row = []
        for j in range(len(matrix1[0])):
            row.append(matrix1[i][j] + matrix2[i][j])
        result.append(row)
    return result

def matrix_product(matrix1, matrix2):
    """Calculate product of two matrices (matrix multiplication)."""
    result = []
    for i in range(len(matrix1)):
        row = []
        for j in range(len(matrix2[0])):
            sum_val = 0
            for k in range(len(matrix2)):
                sum_val += matrix1[i][k] * matrix2[k][j]
            row.append(sum_val)
        result.append(row)
    return result

def row_sum(row):
    """Calculate sum of elements in a row."""
    return sum(row)

def main():
    """Main function for Question 4"""
    print("Matrix Operations Program")
    print("="*60)
    
    # Create two 2x2 matrices
    print("\nEnter elements for first 2x2 matrix:")
    matrix1 = []
    for i in range(2):
        row = []
        for j in range(2):
            val = int(input(f"Enter element [{i}][{j}]: "))
            row.append(val)
        matrix1.append(row)
    
    print("\nEnter elements for second 2x2 matrix:")
    matrix2 = []
    for i in range(2):
        row = []
        for j in range(2):
            val = int(input(f"Enter element [{i}][{j}]: "))
            row.append(val)
        matrix2.append(row)
    
    # Display input matrices
    print("\n" + "="*60)
    print("INPUT MATRICES")
    print("="*60)
    print_matrix(matrix1, "Matrix 1")
    print_matrix(matrix2, "Matrix 2")
    
    # Calculate sum
    sum_matrix = matrix_sum(matrix1, matrix2)
    
    # Calculate product
    product_matrix = matrix_product(matrix1, matrix2)
    
    # Display results
    print("\n" + "="*60)
    print("RESULTS")
    print("="*60)
    print_matrix(sum_matrix, "Sum of Matrices")
    print_matrix(product_matrix, "Product of Matrices")
    
    # Sort rows of product matrix based on row sums
    # Create list of (row, row_sum) tuples
    rows_with_sums = [(row, row_sum(row)) for row in product_matrix]
    
    # Sort by row sum
    rows_with_sums.sort(key=lambda x: x[1])
    
    # Extract sorted rows
    sorted_matrix = [row for row, _ in rows_with_sums]
    
    print("\n" + "="*60)
    print("SORTED MATRIX (by row sums)")
    print("="*60)
    for i, row in enumerate(sorted_matrix):
        print(f"  Row {i}: {row} (sum = {row_sum(row)})")

if __name__ == "__main__":
    main()
