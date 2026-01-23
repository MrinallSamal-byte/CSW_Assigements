"""
Assignment 8 - Question 9 (from Q1000 in questions file)
Compare NumPy random generation vs Python nested loops for performance.
"""

import numpy as np
import time
import random

def generate_with_numpy(rows, cols):
    """
    Generate random matrix using NumPy.
    
    Args:
        rows: Number of rows
        cols: Number of columns
    
    Returns:
        tuple: (matrix, execution_time)
    """
    start_time = time.time()
    matrix = np.random.random((rows, cols))
    end_time = time.time()
    
    return matrix, end_time - start_time

def generate_with_loops(rows, cols):
    """
    Generate random matrix using Python nested loops.
    
    Args:
        rows: Number of rows
        cols: Number of columns
    
    Returns:
        tuple: (matrix, execution_time)
    """
    start_time = time.time()
    matrix = []
    for i in range(rows):
        row = []
        for j in range(cols):
            row.append(random.random())
        matrix.append(row)
    end_time = time.time()
    
    return matrix, end_time - start_time

if __name__ == "__main__":
    sizes = [(100, 100), (500, 500), (1000, 1000)]
    
    print("Performance Comparison: NumPy vs Python Nested Loops")
    print("="*70)
    
    for rows, cols in sizes:
        print(f"\nMatrix Size: {rows} x {cols}")
        print("-" * 70)
        
        # NumPy method
        numpy_matrix, numpy_time = generate_with_numpy(rows, cols)
        print(f"NumPy method:        {numpy_time:.6f} seconds")
        
        # Python loops method
        loop_matrix, loop_time = generate_with_loops(rows, cols)
        print(f"Python loops method: {loop_time:.6f} seconds")
        
        # Comparison
        speedup = loop_time / numpy_time
        print(f"\nSpeedup: {speedup:.2f}x")
        
        if numpy_time < loop_time:
            print(f"NumPy is FASTER by {loop_time - numpy_time:.6f} seconds")
        else:
            print(f"Python loops is FASTER by {numpy_time - loop_time:.6f} seconds")
    
    print("\n" + "="*70)
    print("Conclusion: NumPy is significantly faster for array operations!")

# Solution for Question 9

def main():
    """Main function for Question 9"""
    # TODO: Implement solution
    pass

if __name__ == "__main__":
    main()
