"""
Assignment 8 - Question 4
Return the final outcome as a dictionary with the keys: i) "mean" → indicating whether row-wise or column-wise mean is dominant ii) "std" → indicating whether row-wise or column-wise standard deviation is dominant
"""

import numpy as np

def get_dominant_dimensions(matrix):
    """
    Return dictionary with dominant dimensions for mean and std.
    
    Args:
        matrix: NumPy array
    
    Returns:
        dict: Dictionary with 'mean' and 'std' keys
    """
    row_mean_avg = np.mean(np.mean(matrix, axis=1))
    col_mean_avg = np.mean(np.mean(matrix, axis=0))
    row_std_avg = np.mean(np.std(matrix, axis=1))
    col_std_avg = np.mean(np.std(matrix, axis=0))
    
    return {
        'mean': 'row-wise' if row_mean_avg > col_mean_avg else 'column-wise',
        'std': 'row-wise' if row_std_avg > col_std_avg else 'column-wise'
    }

if __name__ == "__main__":
    matrix = np.random.randint(5, 95, size=(6, 7))
    
    print("Input Matrix:")
    print(matrix)
    print("\n" + "="*50)
    
    result = get_dominant_dimensions(matrix)
    
    print("\nFinal Outcome:")
    print(result)
    print(f"\nMean Dominant: {result['mean']}")
    print(f"Std Dev Dominant: {result['std']}")

# Solution for Question 4

def main():
    """Main function for Question 4"""
    # TODO: Implement solution
    pass

if __name__ == "__main__":
    main()
