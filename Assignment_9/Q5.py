"""
Assignment 9 - Question 5
Display a legend identifying both polynomial curves.
This extends Q2 and Q4 with comprehensive legend.
"""

import numpy as np
import matplotlib.pyplot as plt

def plot_with_legend():
    """
    Plot polynomial functions with comprehensive legend.
    """
    x = np.linspace(-5, 20, 500)
    
    # Compute polynomial values
    y1 = x**3 - 15*x**2 + 25
    y2 = 2*x**2 - 10*x + 5
    
    # Create plot
    plt.figure(figsize=(12, 7))
    line1, = plt.plot(x, y1, 'b-', linewidth=2, label='Cubic: y₁ = x³ - 15x² + 25')
    line2, = plt.plot(x, y2, 'r--', linewidth=2, label='Quadratic: y₂ = 2x² - 10x + 5')
    
    plt.title('Polynomial Functions Comparison', fontsize=14, fontweight='bold')
    plt.xlabel('X-axis: Independent Variable (x)', fontsize=12)
    plt.ylabel('Y-axis: Function Values (y)', fontsize=12)
    
    # Comprehensive legend
    plt.legend(
        handles=[line1, line2],
        loc='upper left',
        fontsize=11,
        frameon=True,
        shadow=True,
        fancybox=True,
        title='Functions',
        title_fontsize=12
    )
    
    plt.grid(True, alpha=0.3, linestyle='--')
    plt.axhline(y=0, color='k', linestyle='-', linewidth=0.5)
    plt.axvline(x=0, color='k', linestyle='-', linewidth=0.5)
    
    # Add annotations for key features
    plt.annotate('Cubic Function', xy=(10, y1[np.argmin(np.abs(x-10))]), 
                xytext=(12, -500), fontsize=10,
                arrowprops=dict(arrowstyle='->', color='blue', lw=1.5))
    plt.annotate('Quadratic Function', xy=(5, y2[np.argmin(np.abs(x-5))]), 
                xytext=(7, 50), fontsize=10,
                arrowprops=dict(arrowstyle='->', color='red', lw=1.5))
    
    plt.tight_layout()
    plt.savefig('/home/runner/work/CSW_Assigements/CSW_Assigements/Assignment_9/Q5_with_legend.png', dpi=300)
    print("Plot saved as 'Q5_with_legend.png'")
    plt.show()

if __name__ == "__main__":
    plot_with_legend()

# Solution for Question 5

def main():
    """Main function for Question 5"""
    # TODO: Implement solution
    pass

if __name__ == "__main__":
    main()
