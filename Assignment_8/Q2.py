"""
Assignment 8 - Question 2
Compare the row-wise and column-wise results separately for mean and standard deviation.
"""

import numpy as np

def compare_statistics(matrix):
    """
    Compare row-wise and column-wise statistics.
    
    Args:
        matrix: NumPy array
    
    Returns:
        dict: Comparison results
    """
    row_mean = np.mean(matrix, axis=1)
    col_mean = np.mean(matrix, axis=0)
    row_std = np.std(matrix, axis=1)
    col_std = np.std(matrix, axis=0)
    
    return {
        'row_mean': row_mean,
        'col_mean': col_mean,
        'row_std': row_std,
        'col_std': col_std,
        'row_mean_avg': np.mean(row_mean),
        'col_mean_avg': np.mean(col_mean),
        'row_std_avg': np.mean(row_std),
        'col_std_avg': np.mean(col_std)
    }

if __name__ == "__main__":
    matrix = np.random.randint(1, 50, size=(4, 5))
    
    print("Input Matrix:")
    print(matrix)
    print("\n" + "="*50)
    
    results = compare_statistics(matrix)
    
    print("\nRow-wise Mean:", results['row_mean'])
    print("Column-wise Mean:", results['col_mean'])
    print(f"\nAverage of Row-wise Means: {results['row_mean_avg']:.2f}")
    print(f"Average of Column-wise Means: {results['col_mean_avg']:.2f}")
    
    print("\n" + "="*50)
    
    print("\nRow-wise Std Dev:", results['row_std'])
    print("Column-wise Std Dev:", results['col_std'])
    print(f"\nAverage of Row-wise Std Dev: {results['row_std_avg']:.2f}")
    print(f"Average of Column-wise Std Dev: {results['col_std_avg']:.2f}")

# Solution for Question 2

def main():
    """Main function for Question 2"""
    # TODO: Implement solution
    pass

if __name__ == "__main__":
    main()
