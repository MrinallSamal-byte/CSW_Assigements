"""
Assignment 9 - Question 4
Add a suitable title, X-axis label, and Y-axis label.
This extends Q2 with proper labeling.
"""

import numpy as np
import matplotlib.pyplot as plt

def plot_with_labels():
    """
    Plot polynomial functions with proper titles and labels.
    """
    x = np.linspace(-5, 20, 500)
    
    # Compute polynomial values
    y1 = x**3 - 15*x**2 + 25
    y2 = 2*x**2 - 10*x + 5
    
    # Create plot
    plt.figure(figsize=(10, 6))
    plt.plot(x, y1, 'b-', linewidth=2, label='y₁ = x³ - 15x² + 25')
    plt.plot(x, y2, 'r--', linewidth=2, label='y₂ = 2x² - 10x + 5')
    
    # Add title and labels
    plt.title('Comparison of Two Polynomial Functions', fontsize=14, fontweight='bold')
    plt.xlabel('X-axis: Independent Variable (x)', fontsize=12)
    plt.ylabel('Y-axis: Function Values (y)', fontsize=12)
    
    plt.legend(fontsize=11, loc='best')
    plt.grid(True, alpha=0.3)
    plt.axhline(y=0, color='k', linestyle='-', linewidth=0.5)
    plt.axvline(x=0, color='k', linestyle='-', linewidth=0.5)
    
    plt.tight_layout()
    plt.savefig('/home/runner/work/CSW_Assigements/CSW_Assigements/Assignment_9/Q4_labeled_plot.png', dpi=300)
    print("Plot saved as 'Q4_labeled_plot.png'")
    plt.show()

if __name__ == "__main__":
    plot_with_labels()

# Solution for Question 4

def main():
    """Main function for Question 4"""
    # TODO: Implement solution
    pass

if __name__ == "__main__":
    main()
