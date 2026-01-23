import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data = {
    'Date': pd.date_range('2020-01-01', periods=100),
    'Confirmed': np.cumsum(np.random.randint(100, 1000, 100)),
    'Deaths': np.cumsum(np.random.randint(5, 50, 100)),
    'Recovered': np.cumsum(np.random.randint(50, 500, 100))
}
df = pd.DataFrame(data)

print(df.head())
print(df.info())

plt.figure(figsize=(10, 6))
plt.plot(df['Date'], df['Confirmed'])
plt.title('Daily COVID-19 Confirmed Cases')
plt.xlabel('Date')
plt.ylabel('Cases')
plt.grid(True)
plt.show()

plt.figure(figsize=(10, 6))
plt.plot(df['Date'], df['Confirmed'], label='Confirmed')
plt.plot(df['Date'], df['Deaths'], label='Deaths')
plt.plot(df['Date'], df['Recovered'], label='Recovered')
plt.title('COVID-19 Trends')
plt.xlabel('Date')
plt.ylabel('Cases')
plt.legend()
plt.grid(True)
plt.show()
