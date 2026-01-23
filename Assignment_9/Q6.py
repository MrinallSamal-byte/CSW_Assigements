import numpy as np
import matplotlib.pyplot as plt

x = np.arange(0, 2*np.pi, 0.1)
sin_vals = np.sin(x)
cos_vals = np.cos(x)

plt.figure(figsize=(10, 6))
plt.plot(x, sin_vals, 'b-', label='Sine',linestyle='solid')
plt.plot(x, cos_vals, 'r--', label='Cosine',linestyle='dashed')
plt.title('Sine and Cosine Functions')
plt.xlabel('X values (radians)')
plt.ylabel('Function values')
plt.legend()
plt.grid(True)
plt.show()
