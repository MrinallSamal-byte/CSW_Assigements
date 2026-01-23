import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data = {
    'Month': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
    'Sales': np.random.randint(10000, 50000, 12)
}
df = pd.DataFrame(data)

print(df.head())
print(df.info())

plt.figure(figsize=(10, 6))
plt.plot(df['Month'], df['Sales'])
plt.title('Monthly Sales Trend')
plt.xlabel('Month')
plt.ylabel('Sales (USD)')
plt.grid(True)
plt.show()

max_sales_month = df.loc[df['Sales'].idxmax()]
print(f"Highest sales in {max_sales_month['Month']}: ${max_sales_month['Sales']}")
