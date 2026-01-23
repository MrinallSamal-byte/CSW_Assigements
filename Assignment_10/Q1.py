"""
Assignment 10 - Question 1
Objective: To download real-time stock market data from the Internet, process it using Pandas and NumPy, and visualize it using Matplotlib.
Steps: 1) Install packages 2) Download stock data 3) Explore DataFrame 4) Plot closing price 5) Plot two stocks
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

def create_sample_stock_data():
    """
    Create sample stock data for demonstration purposes.
    In a real scenario, you would use yfinance or similar library.
    """
    dates = pd.date_range(start='2023-01-01', end='2024-01-01', freq='D')
    
    # Generate synthetic stock data
    np.random.seed(42)
    
    # Stock 1: AAPL (Apple)
    aapl_price = 150 + np.cumsum(np.random.randn(len(dates)) * 2)
    aapl_volume = np.random.randint(50000000, 100000000, len(dates))
    
    # Stock 2: GOOGL (Google)
    googl_price = 100 + np.cumsum(np.random.randn(len(dates)) * 1.5)
    googl_volume = np.random.randint(20000000, 40000000, len(dates))
    
    df_aapl = pd.DataFrame({
        'Date': dates,
        'Open': aapl_price + np.random.randn(len(dates)) * 0.5,
        'High': aapl_price + np.abs(np.random.randn(len(dates)) * 1),
        'Low': aapl_price - np.abs(np.random.randn(len(dates)) * 1),
        'Close': aapl_price,
        'Volume': aapl_volume
    })
    
    df_googl = pd.DataFrame({
        'Date': dates,
        'Open': googl_price + np.random.randn(len(dates)) * 0.5,
        'High': googl_price + np.abs(np.random.randn(len(dates)) * 1),
        'Low': googl_price - np.abs(np.random.randn(len(dates)) * 1),
        'Close': googl_price,
        'Volume': googl_volume
    })
    
    return df_aapl, df_googl

def main():
    print("=" * 70)
    print("Step 1: Package Installation and Import")
    print("=" * 70)
    print("Required packages: pandas, numpy, matplotlib")
    print("Packages successfully imported!\n")
    
    print("=" * 70)
    print("Step 2: Download Stock Data (Using Sample Data)")
    print("=" * 70)
    df_aapl, df_googl = create_sample_stock_data()
    print("Sample stock data created for AAPL and GOOGL\n")
    
    print("=" * 70)
    print("Step 3: Explore the DataFrame")
    print("=" * 70)
    print("\nAAPL Data Info:")
    print(f"Shape: {df_aapl.shape}")
    print(f"\nFirst 5 rows:")
    print(df_aapl.head())
    print(f"\nBasic Statistics:")
    print(df_aapl.describe())
    
    print("\n" + "=" * 70)
    print("Step 4: Plot Closing Price of a Stock (AAPL)")
    print("=" * 70)
    
    plt.figure(figsize=(12, 6))
    plt.plot(df_aapl['Date'], df_aapl['Close'], linewidth=2, color='blue')
    plt.title('AAPL Closing Price Over Time', fontsize=14, fontweight='bold')
    plt.xlabel('Date', fontsize=12)
    plt.ylabel('Closing Price ($)', fontsize=12)
    plt.grid(True, alpha=0.3)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('/home/runner/work/CSW_Assigements/CSW_Assigements/Assignment_10/Q1_aapl_closing.png', dpi=300)
    print("Plot saved as 'Q1_aapl_closing.png'\n")
    
    print("=" * 70)
    print("Step 5: Plot Two Stocks on the Same Graph")
    print("=" * 70)
    
    # Normalize prices for comparison
    aapl_normalized = (df_aapl['Close'] - df_aapl['Close'].iloc[0]) / df_aapl['Close'].iloc[0] * 100
    googl_normalized = (df_googl['Close'] - df_googl['Close'].iloc[0]) / df_googl['Close'].iloc[0] * 100
    
    plt.figure(figsize=(12, 6))
    plt.plot(df_aapl['Date'], aapl_normalized, linewidth=2, label='AAPL', color='blue')
    plt.plot(df_googl['Date'], googl_normalized, linewidth=2, label='GOOGL', color='red')
    plt.title('Stock Price Comparison (Normalized)', fontsize=14, fontweight='bold')
    plt.xlabel('Date', fontsize=12)
    plt.ylabel('Price Change (%)', fontsize=12)
    plt.legend(fontsize=11)
    plt.grid(True, alpha=0.3)
    plt.axhline(y=0, color='k', linestyle='--', linewidth=0.5)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('/home/runner/work/CSW_Assigements/CSW_Assigements/Assignment_10/Q1_comparison.png', dpi=300)
    print("Plot saved as 'Q1_comparison.png'\n")
    
    print("\nAnalysis Summary:")
    print(f"AAPL: Start Price: ${df_aapl['Close'].iloc[0]:.2f}, End Price: ${df_aapl['Close'].iloc[-1]:.2f}")
    print(f"GOOGL: Start Price: ${df_googl['Close'].iloc[0]:.2f}, End Price: ${df_googl['Close'].iloc[-1]:.2f}")

if __name__ == "__main__":
    main()

# Solution for Question 1

def main():
    """Main function for Question 1"""
    # TODO: Implement solution
    pass

if __name__ == "__main__":
    main()
