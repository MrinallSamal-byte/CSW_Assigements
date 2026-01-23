"""
Assignment 8 - Question 3
Determine which dimension (row-wise or column-wise) has the larger overall value for mean and for standard deviation.
"""

import numpy as np

def determine_dominant_dimension(matrix):
    """
    Determine which dimension has larger overall values.
    
    Args:
        matrix: NumPy array
    
    Returns:
        dict: Dominant dimensions for mean and std
    """
    row_mean = np.mean(matrix, axis=1)
    col_mean = np.mean(matrix, axis=0)
    row_std = np.std(matrix, axis=1)
    col_std = np.std(matrix, axis=0)
    
    row_mean_avg = np.mean(row_mean)
    col_mean_avg = np.mean(col_mean)
    row_std_avg = np.mean(row_std)
    col_std_avg = np.mean(col_std)
    
    mean_dominant = "row-wise" if row_mean_avg > col_mean_avg else "column-wise"
    std_dominant = "row-wise" if row_std_avg > col_std_avg else "column-wise"
    
    return {
        'mean_dominant': mean_dominant,
        'std_dominant': std_dominant,
        'row_mean_avg': row_mean_avg,
        'col_mean_avg': col_mean_avg,
        'row_std_avg': row_std_avg,
        'col_std_avg': col_std_avg
    }

if __name__ == "__main__":
    matrix = np.random.randint(10, 100, size=(5, 6))
    
    print("Input Matrix:")
    print(matrix)
    print("\n" + "="*50)
    
    result = determine_dominant_dimension(matrix)
    
    print(f"\nRow-wise Mean Average: {result['row_mean_avg']:.2f}")
    print(f"Column-wise Mean Average: {result['col_mean_avg']:.2f}")
    print(f"Mean Dominant: {result['mean_dominant']}")
    
    print(f"\nRow-wise Std Dev Average: {result['row_std_avg']:.2f}")
    print(f"Column-wise Std Dev Average: {result['col_std_avg']:.2f}")
    print(f"Std Dev Dominant: {result['std_dominant']}")

# Solution for Question 3

def main():
    """Main function for Question 3"""
    # TODO: Implement solution
    pass

if __name__ == "__main__":
    main()
