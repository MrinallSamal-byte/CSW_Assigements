import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 2*np.pi, 100)
y1 = np.sin(x)
y2 = np.cos(x)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

ax1.plot(x, y1)
ax1.set_title('Sine Function')
ax1.grid(True)

ax2.plot(x, y2, 'r')
ax2.set_title('Cosine Function')
ax2.grid(True)

plt.tight_layout()
plt.show()
