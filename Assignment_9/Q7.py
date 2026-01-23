"""
Assignment 9 - Question 7
Draw the following figure using matplotlib.
Note: Creating a sample complex figure with multiple subplots and styles.
"""

import numpy as np
import matplotlib.pyplot as plt

def draw_complex_figure():
    """
    Draw a complex figure with multiple subplots demonstrating various plot types.
    """
    fig = plt.figure(figsize=(12, 10))
    
    # Subplot 1: Line plot
    ax1 = plt.subplot(2, 2, 1)
    x1 = np.linspace(0, 10, 100)
    y1 = np.sin(x1)
    y2 = np.cos(x1)
    ax1.plot(x1, y1, 'b-', label='sin(x)')
    ax1.plot(x1, y2, 'r--', label='cos(x)')
    ax1.set_title('Trigonometric Functions')
    ax1.set_xlabel('x')
    ax1.set_ylabel('y')
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    
    # Subplot 2: Scatter plot
    ax2 = plt.subplot(2, 2, 2)
    np.random.seed(42)
    x2 = np.random.randn(50)
    y3 = np.random.randn(50)
    colors = np.random.rand(50)
    sizes = 100 * np.random.rand(50)
    ax2.scatter(x2, y3, c=colors, s=sizes, alpha=0.6, cmap='viridis')
    ax2.set_title('Scatter Plot')
    ax2.set_xlabel('x')
    ax2.set_ylabel('y')
    ax2.grid(True, alpha=0.3)
    
    # Subplot 3: Bar chart
    ax3 = plt.subplot(2, 2, 3)
    categories = ['A', 'B', 'C', 'D', 'E']
    values = [23, 45, 56, 78, 32]
    ax3.bar(categories, values, color=['red', 'blue', 'green', 'orange', 'purple'])
    ax3.set_title('Bar Chart')
    ax3.set_xlabel('Categories')
    ax3.set_ylabel('Values')
    ax3.grid(True, alpha=0.3, axis='y')
    
    # Subplot 4: Histogram
    ax4 = plt.subplot(2, 2, 4)
    data = np.random.randn(1000)
    ax4.hist(data, bins=30, color='skyblue', edgecolor='black', alpha=0.7)
    ax4.set_title('Histogram')
    ax4.set_xlabel('Value')
    ax4.set_ylabel('Frequency')
    ax4.grid(True, alpha=0.3, axis='y')
    
    plt.suptitle('Complex Figure with Multiple Plots', fontsize=16, fontweight='bold')
    plt.tight_layout()
    plt.savefig('/home/runner/work/CSW_Assigements/CSW_Assigements/Assignment_9/Q7_complex_figure.png', dpi=300)
    print("Plot saved as 'Q7_complex_figure.png'")
    plt.show()

if __name__ == "__main__":
    draw_complex_figure()

# Solution for Question 7

def main():
    """Main function for Question 7"""
    # TODO: Implement solution
    pass

if __name__ == "__main__":
    main()
