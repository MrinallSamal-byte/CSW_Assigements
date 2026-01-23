"""
Assignment 9 - Question 6
Visualize the sine and cosine functions using NumPy and Matplotlib.
Generate the x values from 0 to 2π with an interval of 0.1.
"""

import numpy as np
import matplotlib.pyplot as plt

def plot_sine_cosine():
    """
    Plot sine and cosine functions from 0 to 2π with specified styling.
    """
    # Generate x values from 0 to 2π with interval 0.1
    x = np.arange(0, 2*np.pi, 0.1)
    
    # Compute sine and cosine values
    y_sin = np.sin(x)
    y_cos = np.cos(x)
    
    # Create plot
    plt.figure(figsize=(10, 6))
    
    # Plot sine in blue with solid line
    plt.plot(x, y_sin, 'b-', linewidth=2, label='sin(x)')
    
    # Plot cosine in red with dashed line
    plt.plot(x, y_cos, 'r--', linewidth=2, label='cos(x)')
    
    # Add labels and title
    plt.xlabel('X values (radians)', fontsize=12)
    plt.ylabel('Function values', fontsize=12)
    plt.title('Sine and Cosine Functions', fontsize=14, fontweight='bold')
    
    # Add legend
    plt.legend(fontsize=11, loc='upper right')
    
    # Add grid
    plt.grid(True, alpha=0.3)
    
    # Add horizontal line at y=0
    plt.axhline(y=0, color='k', linestyle='-', linewidth=0.5)
    
    # Set x-axis ticks at important points
    pi_ticks = [0, np.pi/2, np.pi, 3*np.pi/2, 2*np.pi]
    pi_labels = ['0', 'π/2', 'π', '3π/2', '2π']
    plt.xticks(pi_ticks, pi_labels)
    
    plt.tight_layout()
    plt.savefig('/home/runner/work/CSW_Assigements/CSW_Assigements/Assignment_9/Q6_sine_cosine.png', dpi=300)
    print("Plot saved as 'Q6_sine_cosine.png'")
    plt.show()

if __name__ == "__main__":
    plot_sine_cosine()
