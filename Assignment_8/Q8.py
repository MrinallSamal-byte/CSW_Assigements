"""
Assignment 8 - Question 8
Design a method to generate a 4 × 5 matrix such that the elements of each row are randomly generated within a specific range defined by the row index. For the row at index i (0-based indexing), the values should be generated in the range (i + 1) to (i + 9). After constructing the matrix.
"""

import numpy as np

def generate_row_dependent_matrix(rows=4, cols=5):
    """
    Generate a matrix where each row has values in a range dependent on row index.
    For row i (0-based), values are in range [i+1, i+9].
    
    Args:
        rows: Number of rows
        cols: Number of columns
    
    Returns:
        numpy.ndarray: Generated matrix
    """
    matrix = np.zeros((rows, cols), dtype=int)
    
    for i in range(rows):
        low = i + 1
        high = i + 10  # +10 because randint is exclusive of upper bound
        matrix[i] = np.random.randint(low, high, size=cols)
    
    return matrix

def analyze_matrix(matrix):
    """
    Analyze the generated matrix.
    
    Args:
        matrix: NumPy array
    
    Returns:
        dict: Analysis results
    """
    analysis = {
        'matrix': matrix,
        'row_means': np.mean(matrix, axis=1),
        'row_sums': np.sum(matrix, axis=1),
        'col_means': np.mean(matrix, axis=0),
        'overall_mean': np.mean(matrix),
        'overall_std': np.std(matrix)
    }
    
    return analysis

if __name__ == "__main__":
    print("Generating 4x5 matrix with row-dependent ranges:")
    print("Row 0: values in [1, 9]")
    print("Row 1: values in [2, 10]")
    print("Row 2: values in [3, 11]")
    print("Row 3: values in [4, 12]")
    print("\n" + "="*50)
    
    matrix = generate_row_dependent_matrix(4, 5)
    analysis = analyze_matrix(matrix)
    
    print("\nGenerated Matrix:")
    print(matrix)
    
    print("\n" + "="*50)
    print("\nAnalysis:")
    print(f"Row-wise Means: {analysis['row_means']}")
    print(f"Row-wise Sums: {analysis['row_sums']}")
    print(f"Column-wise Means: {analysis['col_means']}")
    print(f"Overall Mean: {analysis['overall_mean']:.2f}")
    print(f"Overall Std Dev: {analysis['overall_std']:.2f}")

# Solution for Question 8

def main():
    """Main function for Question 8"""
    # TODO: Implement solution
    pass

if __name__ == "__main__":
    main()
