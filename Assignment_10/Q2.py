import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data = {
    'Date': pd.date_range('2024-01-01', periods=30),
    'Temperature': np.random.randint(20, 35, 30)
}
df = pd.DataFrame(data)

print(df.head())
print(df.info())

plt.figure(figsize=(10, 6))
plt.plot(df['Date'], df['Temperature'])
plt.title('Daily Temperature Trend')
plt.xlabel('Date')
plt.ylabel('Temperature (°C)')
plt.grid(True)
plt.show()
