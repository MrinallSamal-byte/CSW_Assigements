import matplotlib.pyplot as plt
import numpy as np
y = np.array([1,0,-1,-1,0,1,1])
x1 = np.array([2,2.5,3,2,2.5,3,2])
x2 = -x1
plt.plot(x1,y,color='green')
plt.plot(x2,y,color='red')
plt.grid()
plt.show()
