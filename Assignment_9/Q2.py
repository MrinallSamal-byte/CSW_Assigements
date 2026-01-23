"""
Assignment 9 - Question 2
Compute and plot two polynomial functions on the same graph: o y1=x3−15x2+25 o y2=2x2−10x+5. Use different colors or line styles to clearly distinguish the two curves.
"""

import numpy as np
import matplotlib.pyplot as plt

def plot_polynomials():
    """
    Plot two polynomial functions on the same graph.
    y1 = x^3 - 15x^2 + 25
    y2 = 2x^2 - 10x + 5
    """
    x = np.linspace(-5, 20, 500)
    
    # Compute polynomial values
    y1 = x**3 - 15*x**2 + 25
    y2 = 2*x**2 - 10*x + 5
    
    # Create plot
    plt.figure(figsize=(10, 6))
    plt.plot(x, y1, 'b-', linewidth=2, label='y₁ = x³ - 15x² + 25')
    plt.plot(x, y2, 'r--', linewidth=2, label='y₂ = 2x² - 10x + 5')
    
    plt.xlabel('x', fontsize=12)
    plt.ylabel('y', fontsize=12)
    plt.title('Polynomial Functions', fontsize=14, fontweight='bold')
    plt.legend(fontsize=11)
    plt.grid(True, alpha=0.3)
    plt.axhline(y=0, color='k', linestyle='-', linewidth=0.5)
    plt.axvline(x=0, color='k', linestyle='-', linewidth=0.5)
    
    plt.tight_layout()
    plt.savefig('/home/runner/work/CSW_Assigements/CSW_Assigements/Assignment_9/Q2_polynomials.png', dpi=300)
    print("Plot saved as 'Q2_polynomials.png'")
    plt.show()

if __name__ == "__main__":
    plot_polynomials()

# Solution for Question 2

def main():
    """Main function for Question 2"""
    # TODO: Implement solution
    pass

if __name__ == "__main__":
    main()
