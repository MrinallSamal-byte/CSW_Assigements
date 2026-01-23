"""
Assignment 9 - Question 8
Plot two normalized vectors from the origin using Matplotlib. Represent vector v1 in green color and vector v2 in red color. Ensure that both vectors originate from the origin, and include a legend to identify them clearly.
"""

import numpy as np
import matplotlib.pyplot as plt

def plot_normalized_vectors():
    """
    Plot two normalized vectors from the origin.
    """
    # Define two vectors
    v1 = np.array([3, 4])
    v2 = np.array([5, 2])
    
    # Normalize vectors
    v1_norm = v1 / np.linalg.norm(v1)
    v2_norm = v2 / np.linalg.norm(v2)
    
    # Create figure
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    # Plot 1: Original vectors
    ax1.quiver(0, 0, v1[0], v1[1], angles='xy', scale_units='xy', scale=1, 
               color='green', width=0.01, label=f'v1 = [{v1[0]}, {v1[1]}]')
    ax1.quiver(0, 0, v2[0], v2[1], angles='xy', scale_units='xy', scale=1, 
               color='red', width=0.01, label=f'v2 = [{v2[0]}, {v2[1]}]')
    
    ax1.set_xlim(-1, 6)
    ax1.set_ylim(-1, 5)
    ax1.set_aspect('equal')
    ax1.grid(True, alpha=0.3)
    ax1.axhline(y=0, color='k', linewidth=0.5)
    ax1.axvline(x=0, color='k', linewidth=0.5)
    ax1.set_xlabel('X', fontsize=12)
    ax1.set_ylabel('Y', fontsize=12)
    ax1.set_title('Original Vectors', fontsize=14, fontweight='bold')
    ax1.legend(fontsize=10)
    
    # Plot 2: Normalized vectors
    ax2.quiver(0, 0, v1_norm[0], v1_norm[1], angles='xy', scale_units='xy', scale=1, 
               color='green', width=0.015, label=f'v1_norm = [{v1_norm[0]:.3f}, {v1_norm[1]:.3f}]')
    ax2.quiver(0, 0, v2_norm[0], v2_norm[1], angles='xy', scale_units='xy', scale=1, 
               color='red', width=0.015, label=f'v2_norm = [{v2_norm[0]:.3f}, {v2_norm[1]:.3f}]')
    
    # Draw unit circle
    circle = plt.Circle((0, 0), 1, fill=False, color='blue', linestyle='--', linewidth=1, alpha=0.5)
    ax2.add_patch(circle)
    
    ax2.set_xlim(-1.5, 1.5)
    ax2.set_ylim(-1.5, 1.5)
    ax2.set_aspect('equal')
    ax2.grid(True, alpha=0.3)
    ax2.axhline(y=0, color='k', linewidth=0.5)
    ax2.axvline(x=0, color='k', linewidth=0.5)
    ax2.set_xlabel('X', fontsize=12)
    ax2.set_ylabel('Y', fontsize=12)
    ax2.set_title('Normalized Vectors (Unit Circle)', fontsize=14, fontweight='bold')
    ax2.legend(fontsize=9, loc='upper right')
    
    plt.suptitle('Vector Normalization Visualization', fontsize=16, fontweight='bold')
    plt.tight_layout()
    plt.savefig('/home/runner/work/CSW_Assigements/CSW_Assigements/Assignment_9/Q8_normalized_vectors.png', dpi=300)
    print("Plot saved as 'Q8_normalized_vectors.png'")
    
    print("\nVector Information:")
    print(f"v1: {v1}, magnitude: {np.linalg.norm(v1):.4f}")
    print(f"v1_normalized: {v1_norm}, magnitude: {np.linalg.norm(v1_norm):.4f}")
    print(f"\nv2: {v2}, magnitude: {np.linalg.norm(v2):.4f}")
    print(f"v2_normalized: {v2_norm}, magnitude: {np.linalg.norm(v2_norm):.4f}")
    
    plt.show()

if __name__ == "__main__":
    plot_normalized_vectors()

# Solution for Question 8

def main():
    """Main function for Question 8"""
    # TODO: Implement solution
    pass

if __name__ == "__main__":
    main()
