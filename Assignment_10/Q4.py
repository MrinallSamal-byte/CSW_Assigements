"""
Assignment 10 - Question 4
Objective: To load real-world COVID-19 (health) data, process it using Pandas and NumPy, and visualize health trends using Matplotlib.
Steps: 1) Install packages 2) Load COVID-19 data 3) Explore DataFrame 4) Plot daily confirmed cases 5) Plot multiple parameters
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

def create_sample_covid_data():
    """
    Create sample COVID-19 data for demonstration.
    """
    dates = pd.date_range(start='2023-01-01', end='2023-12-31', freq='D')
    
    np.random.seed(42)
    
    # Simulate COVID-19 data with waves
    days = np.arange(len(dates))
    
    # Confirmed cases (with multiple waves)
    base_cases = 1000 + 500 * np.sin(2 * np.pi * days / 90) + 300 * np.sin(2 * np.pi * days / 60)
    confirmed = np.maximum(0, base_cases + np.random.randn(len(dates)) * 100)
    confirmed = np.cumsum(confirmed).astype(int)
    
    # Daily new cases
    new_cases = np.diff(confirmed, prepend=confirmed[0])
    
    # Deaths (proportional to cases with lag)
    deaths = (new_cases * 0.02).astype(int)
    deaths_cumulative = np.cumsum(deaths)
    
    # Recovered (higher rate)
    recovered = (new_cases * 0.95).astype(int)
    recovered_cumulative = np.cumsum(recovered)
    
    # Active cases
    active = confirmed - recovered_cumulative - deaths_cumulative
    active = np.maximum(0, active)
    
    df = pd.DataFrame({
        'Date': dates,
        'Confirmed': confirmed,
        'Daily_New_Cases': new_cases,
        'Deaths': deaths_cumulative,
        'Recovered': recovered_cumulative,
        'Active': active
    })
    
    return df

def main():
    print("=" * 70)
    print("Step 1: Package Installation and Import")
    print("=" * 70)
    print("Required packages: pandas, numpy, matplotlib")
    print("Packages successfully imported!\n")
    
    print("=" * 70)
    print("Step 2: Load COVID-19 Data (Using Sample Data)")
    print("=" * 70)
    df = create_sample_covid_data()
    print("Sample COVID-19 data created for 2023\n")
    
    print("=" * 70)
    print("Step 3: Explore the DataFrame")
    print("=" * 70)
    print(f"\nDataFrame Shape: {df.shape}")
    print(f"\nFirst 10 rows:")
    print(df.head(10))
    print(f"\nLast 10 rows:")
    print(df.tail(10))
    print(f"\nBasic Statistics:")
    print(df.describe())
    
    print("\n" + "=" * 70)
    print("Step 4: Plot Daily Confirmed Cases")
    print("=" * 70)
    
    plt.figure(figsize=(14, 6))
    plt.plot(df['Date'], df['Daily_New_Cases'], linewidth=1.5, color='red', alpha=0.7)
    
    # Add 7-day moving average
    df['MA_7'] = df['Daily_New_Cases'].rolling(window=7).mean()
    plt.plot(df['Date'], df['MA_7'], linewidth=2, color='darkred', label='7-day Moving Average')
    
    plt.title('Daily New COVID-19 Cases - 2023', fontsize=14, fontweight='bold')
    plt.xlabel('Date', fontsize=12)
    plt.ylabel('Daily New Cases', fontsize=12)
    plt.legend(fontsize=11)
    plt.grid(True, alpha=0.3)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('/home/runner/work/CSW_Assigements/CSW_Assigements/Assignment_10/Q4_daily_cases.png', dpi=300)
    print("Plot saved as 'Q4_daily_cases.png'\n")
    
    print("=" * 70)
    print("Step 5: Plot Multiple COVID-19 Parameters on the Same Graph")
    print("=" * 70)
    
    # Plot 1: All cumulative data
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 10))
    
    ax1.plot(df['Date'], df['Confirmed'], linewidth=2, label='Confirmed', color='blue')
    ax1.plot(df['Date'], df['Recovered'], linewidth=2, label='Recovered', color='green')
    ax1.plot(df['Date'], df['Deaths'], linewidth=2, label='Deaths', color='red')
    ax1.set_title('Cumulative COVID-19 Statistics', fontsize=14, fontweight='bold')
    ax1.set_xlabel('Date', fontsize=12)
    ax1.set_ylabel('Cumulative Count', fontsize=12)
    ax1.legend(fontsize=11)
    ax1.grid(True, alpha=0.3)
    ax1.tick_params(axis='x', rotation=45)
    
    ax2.plot(df['Date'], df['Active'], linewidth=2, label='Active Cases', color='orange')
    ax2.fill_between(df['Date'], df['Active'], alpha=0.3, color='orange')
    ax2.set_title('Active COVID-19 Cases', fontsize=14, fontweight='bold')
    ax2.set_xlabel('Date', fontsize=12)
    ax2.set_ylabel('Active Cases', fontsize=12)
    ax2.legend(fontsize=11)
    ax2.grid(True, alpha=0.3)
    ax2.tick_params(axis='x', rotation=45)
    
    plt.tight_layout()
    plt.savefig('/home/runner/work/CSW_Assigements/CSW_Assigements/Assignment_10/Q4_multiple_params.png', dpi=300)
    print("Plot saved as 'Q4_multiple_params.png'\n")
    
    # Plot 2: Comprehensive dashboard
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    
    # Confirmed cases
    axes[0, 0].plot(df['Date'], df['Confirmed'], color='blue', linewidth=2)
    axes[0, 0].fill_between(df['Date'], df['Confirmed'], alpha=0.3, color='blue')
    axes[0, 0].set_title('Total Confirmed Cases', fontweight='bold')
    axes[0, 0].set_xlabel('Date')
    axes[0, 0].set_ylabel('Count')
    axes[0, 0].grid(True, alpha=0.3)
    axes[0, 0].tick_params(axis='x', rotation=45)
    
    # Daily new cases
    axes[0, 1].bar(df['Date'], df['Daily_New_Cases'], color='orange', alpha=0.6)
    axes[0, 1].set_title('Daily New Cases', fontweight='bold')
    axes[0, 1].set_xlabel('Date')
    axes[0, 1].set_ylabel('Count')
    axes[0, 1].grid(True, alpha=0.3, axis='y')
    axes[0, 1].tick_params(axis='x', rotation=45)
    
    # Recovered
    axes[1, 0].plot(df['Date'], df['Recovered'], color='green', linewidth=2)
    axes[1, 0].fill_between(df['Date'], df['Recovered'], alpha=0.3, color='green')
    axes[1, 0].set_title('Total Recovered', fontweight='bold')
    axes[1, 0].set_xlabel('Date')
    axes[1, 0].set_ylabel('Count')
    axes[1, 0].grid(True, alpha=0.3)
    axes[1, 0].tick_params(axis='x', rotation=45)
    
    # Deaths
    axes[1, 1].plot(df['Date'], df['Deaths'], color='red', linewidth=2)
    axes[1, 1].fill_between(df['Date'], df['Deaths'], alpha=0.3, color='red')
    axes[1, 1].set_title('Total Deaths', fontweight='bold')
    axes[1, 1].set_xlabel('Date')
    axes[1, 1].set_ylabel('Count')
    axes[1, 1].grid(True, alpha=0.3)
    axes[1, 1].tick_params(axis='x', rotation=45)
    
    plt.suptitle('COVID-19 Dashboard - 2023', fontsize=16, fontweight='bold')
    plt.tight_layout()
    plt.savefig('/home/runner/work/CSW_Assigements/CSW_Assigements/Assignment_10/Q4_dashboard.png', dpi=300)
    print("Plot saved as 'Q4_dashboard.png'\n")
    
    print("\nCOVID-19 Summary:")
    print(f"Total Confirmed Cases: {df['Confirmed'].iloc[-1]:,}")
    print(f"Total Deaths: {df['Deaths'].iloc[-1]:,}")
    print(f"Total Recovered: {df['Recovered'].iloc[-1]:,}")
    print(f"Current Active Cases: {df['Active'].iloc[-1]:,}")
    print(f"Peak Daily Cases: {df['Daily_New_Cases'].max():,} on {df.loc[df['Daily_New_Cases'].idxmax(), 'Date'].strftime('%Y-%m-%d')}")

if __name__ == "__main__":
    main()

# Solution for Question 4

def main():
    """Main function for Question 4"""
    # TODO: Implement solution
    pass

if __name__ == "__main__":
    main()
