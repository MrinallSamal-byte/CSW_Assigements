"""
Assignment 8 - Question 5
Generate a three-dimensional array and normalize the data independently along each dimension.
"""

import numpy as np

def normalize_3d_array(array):
    """
    Normalize a 3D array independently along each dimension.
    
    Args:
        array: 3D NumPy array
    
    Returns:
        dict: Normalized arrays along each dimension
    """
    # Normalize along axis 0 (depth)
    norm_axis0 = (array - np.mean(array, axis=0)) / np.std(array, axis=0)
    
    # Normalize along axis 1 (rows)
    norm_axis1 = (array - np.mean(array, axis=1, keepdims=True)) / np.std(array, axis=1, keepdims=True)
    
    # Normalize along axis 2 (columns)
    norm_axis2 = (array - np.mean(array, axis=2, keepdims=True)) / np.std(array, axis=2, keepdims=True)
    
    return {
        'original': array,
        'normalized_axis0': norm_axis0,
        'normalized_axis1': norm_axis1,
        'normalized_axis2': norm_axis2
    }

if __name__ == "__main__":
    # Generate 3D array (3x4x5)
    array_3d = np.random.randint(10, 100, size=(3, 4, 5))
    
    print("Original 3D Array:")
    print(array_3d)
    print(f"Shape: {array_3d.shape}")
    print("\n" + "="*50)
    
    results = normalize_3d_array(array_3d)
    
    print("\nNormalized along Axis 0 (depth):")
    print(results['normalized_axis0'])
    print(f"Mean (close to zero): {np.mean(results['normalized_axis0'], axis=0)}")
    print(f"Std (close to one): {np.std(results['normalized_axis0'], axis=0)}")
    
    print("\n" + "="*50)
    print("\nNormalized along Axis 1 (rows):")
    print(results['normalized_axis1'])
    
    print("\n" + "="*50)
    print("\nNormalized along Axis 2 (columns):")
    print(results['normalized_axis2'])

# Solution for Question 5

def main():
    """Main function for Question 5"""
    # TODO: Implement solution
    pass

if __name__ == "__main__":
    main()
