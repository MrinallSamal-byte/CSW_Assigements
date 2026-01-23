"""
Assignment 8 - Question 6
Design a method in python to generate a NumPy array of 1000 observations and calculate its mean and standard deviation. Design another method to analyze the distribution by counting the number of values that lie within one, two, and three standard deviation intervals around the mean, which will be stored in a dictionary. Print the dictionary outside of the method.
"""

import numpy as np

def generate_data(size=1000):
    """
    Generate a NumPy array and calculate mean and std dev.
    
    Args:
        size: Number of observations
    
    Returns:
        tuple: (data, mean, std_dev)
    """
    data = np.random.randn(size)
    mean = np.mean(data)
    std_dev = np.std(data)
    
    return data, mean, std_dev

def analyze_distribution(data, mean, std_dev):
    """
    Analyze distribution by counting values within standard deviation intervals.
    
    Args:
        data: NumPy array
        mean: Mean of data
        std_dev: Standard deviation of data
    
    Returns:
        dict: Count of values within 1, 2, and 3 std dev intervals
    """
    within_1std = np.sum(np.abs(data - mean) <= std_dev)
    within_2std = np.sum(np.abs(data - mean) <= 2 * std_dev)
    within_3std = np.sum(np.abs(data - mean) <= 3 * std_dev)
    
    return {
        'within_1_std': within_1std,
        'within_2_std': within_2std,
        'within_3_std': within_3std,
        'percentage_1_std': (within_1std / len(data)) * 100,
        'percentage_2_std': (within_2std / len(data)) * 100,
        'percentage_3_std': (within_3std / len(data)) * 100
    }

if __name__ == "__main__":
    # Generate data
    data, mean, std_dev = generate_data(1000)
    
    print("Data Statistics:")
    print(f"Number of observations: {len(data)}")
    print(f"Mean: {mean:.4f}")
    print(f"Standard Deviation: {std_dev:.4f}")
    print("\n" + "="*50)
    
    # Analyze distribution
    distribution_dict = analyze_distribution(data, mean, std_dev)
    
    print("\nDistribution Analysis:")
    print(distribution_dict)
    print(f"\nWithin 1 std dev: {distribution_dict['within_1_std']} values ({distribution_dict['percentage_1_std']:.2f}%)")
    print(f"Within 2 std dev: {distribution_dict['within_2_std']} values ({distribution_dict['percentage_2_std']:.2f}%)")
    print(f"Within 3 std dev: {distribution_dict['within_3_std']} values ({distribution_dict['percentage_3_std']:.2f}%)")
    print("\nNote: For normal distribution, expected percentages are ~68%, ~95%, and ~99.7%")

# Solution for Question 6

def main():
    """Main function for Question 6"""
    # TODO: Implement solution
    pass

if __name__ == "__main__":
    main()
