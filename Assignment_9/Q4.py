import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 2*np.pi, 50)
sin_vals = np.sin(x)
cos_vals = np.cos(x)
tan_vals = np.tan(x)

plt.figure(figsize=(10, 6))
plt.plot(x, sin_vals, label='Sine')
plt.plot(x, cos_vals, label='Cosine')
plt.plot(x, tan_vals, label='Tangent')
plt.title('Trigonometric Functions')
plt.xlabel('X')
plt.ylabel('Y')
plt.legend()
plt.grid(True)
plt.ylim(-5, 5)
plt.show()
