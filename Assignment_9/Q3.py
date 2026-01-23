"""
Assignment 9 - Question 3
Plot the sine, cosine, and tangent curve using Matplotlib
"""

import numpy as np
import matplotlib.pyplot as plt

def plot_trig_functions():
    """
    Plot sine, cosine, and tangent functions.
    """
    x = np.linspace(-2*np.pi, 2*np.pi, 1000)
    
    # Compute trigonometric values
    y_sin = np.sin(x)
    y_cos = np.cos(x)
    y_tan = np.tan(x)
    
    # Clip tangent values for better visualization
    y_tan_clipped = np.clip(y_tan, -10, 10)
    
    # Create plot
    plt.figure(figsize=(12, 6))
    plt.plot(x, y_sin, 'b-', linewidth=2, label='sin(x)')
    plt.plot(x, y_cos, 'r-', linewidth=2, label='cos(x)')
    plt.plot(x, y_tan_clipped, 'g-', linewidth=1.5, label='tan(x) [clipped]')
    
    plt.xlabel('x (radians)', fontsize=12)
    plt.ylabel('y', fontsize=12)
    plt.title('Trigonometric Functions', fontsize=14, fontweight='bold')
    plt.legend(fontsize=11)
    plt.grid(True, alpha=0.3)
    plt.axhline(y=0, color='k', linestyle='-', linewidth=0.5)
    plt.axvline(x=0, color='k', linestyle='-', linewidth=0.5)
    plt.ylim(-3, 3)
    
    # Add pi markers on x-axis
    pi_ticks = [-2*np.pi, -np.pi, 0, np.pi, 2*np.pi]
    pi_labels = ['-2π', '-π', '0', 'π', '2π']
    plt.xticks(pi_ticks, pi_labels)
    
    plt.tight_layout()
    plt.savefig('/home/runner/work/CSW_Assigements/CSW_Assigements/Assignment_9/Q3_trig_functions.png', dpi=300)
    print("Plot saved as 'Q3_trig_functions.png'")
    plt.show()

if __name__ == "__main__":
    plot_trig_functions()

# Solution for Question 3

def main():
    """Main function for Question 3"""
    # TODO: Implement solution
    pass

if __name__ == "__main__":
    main()
