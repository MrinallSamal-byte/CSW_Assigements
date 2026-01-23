import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-20, 25, 100)
y1 = x**3 - 15*x**2 + 25
y2 = 2*x**2 - 10*x + 5

plt.figure(figsize=(10, 6))
plt.plot(x, y1, 'b-', label='y1 = x³ - 15x² + 25')
plt.plot(x, y2, 'r--', label='y2 = 2x² - 10x + 5')
plt.title('Polynomial Functions')
plt.xlabel('X values')
plt.ylabel('Y values')
plt.legend()
plt.grid(True)
plt.show()
