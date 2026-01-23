"""
Assignment 8 - Question 1
Compute the mean and standard deviation row-wise and column-wise.
"""

import numpy as np

def compute_statistics(matrix):
    """
    Compute mean and standard deviation row-wise and column-wise.
    
    Args:
        matrix: NumPy array
    
    Returns:
        dict: Dictionary containing row-wise and column-wise statistics
    """
    row_mean = np.mean(matrix, axis=1)
    col_mean = np.mean(matrix, axis=0)
    row_std = np.std(matrix, axis=1)
    col_std = np.std(matrix, axis=0)
    
    return {
        'row_mean': row_mean,
        'col_mean': col_mean,
        'row_std': row_std,
        'col_std': col_std
    }

if __name__ == "__main__":
    # Test with sample data
    matrix = np.array([
        [12, 15, 18, 21],
        [24, 27, 30, 33],
        [36, 39, 42, 45]
    ])
    
    print("Input Matrix:")
    print(matrix)
    print("\n" + "="*50)
    
    stats = compute_statistics(matrix)
    
    print("\nRow-wise Statistics:")
    print(f"Mean: {stats['row_mean']}")
    print(f"Standard Deviation: {stats['row_std']}")
    
    print("\nColumn-wise Statistics:")
    print(f"Mean: {stats['col_mean']}")
    print(f"Standard Deviation: {stats['col_std']}")

# Solution for Question 1

def main():
    """Main function for Question 1"""
    # TODO: Implement solution
    pass

if __name__ == "__main__":
    main()
