import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data = {
    'Year': list(range(2000, 2025)),
    'Region1': np.linspace(100000000, 150000000, 25),
    'Region2': np.linspace(80000000, 120000000, 25)
}
df = pd.DataFrame(data)

print(df.head())
print(df.info())

plt.figure(figsize=(10, 6))
plt.plot(df['Year'], df['Region1'])
plt.title('Population Growth - Region 1')
plt.xlabel('Year')
plt.ylabel('Population')
plt.grid(True)
plt.show()

plt.figure(figsize=(10, 6))
plt.plot(df['Year'], df['Region1'], label='Region 1')
plt.plot(df['Year'], df['Region2'], label='Region 2')
plt.title('Population Growth Comparison')
plt.xlabel('Year')
plt.ylabel('Population')
plt.legend()
plt.grid(True)
plt.show()
