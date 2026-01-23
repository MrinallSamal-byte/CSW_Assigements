import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import yfinance as yf

stock_data = yf.download('AAPL', start='2023-01-01', end='2024-01-01')

print(stock_data.head())
print(stock_data.info())

plt.figure(figsize=(10, 6))
plt.plot(stock_data.index, stock_data['Close'])
plt.title('AAPL Stock Closing Price')
plt.xlabel('Date')
plt.ylabel('Price (USD)')
plt.grid(True)
plt.show()

stock1 = yf.download('AAPL', start='2023-01-01', end='2024-01-01')
stock2 = yf.download('GOOGL', start='2023-01-01', end='2024-01-01')

plt.figure(figsize=(10, 6))
plt.plot(stock1.index, stock1['Close'], label='AAPL')
plt.plot(stock2.index, stock2['Close'], label='GOOGL')
plt.title('Stock Comparison')
plt.xlabel('Date')
plt.ylabel('Price (USD)')
plt.legend()
plt.grid(True)
plt.show()
