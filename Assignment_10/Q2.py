"""
Assignment 10 - Question 2
Objective: To download or load real-world weather data, process it using Pandas and NumPy, and visualize weather trends using Matplotlib.
Steps: 1) Install packages 2) Load weather data 3) Explore DataFrame 4) Plot temperature trend 5) Add labels and legend
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

def create_sample_weather_data():
    """
    Create sample weather data for demonstration.
    """
    dates = pd.date_range(start='2023-01-01', end='2023-12-31', freq='D')
    
    np.random.seed(42)
    
    # Generate temperature data with seasonal pattern
    days = np.arange(len(dates))
    base_temp = 20 + 15 * np.sin(2 * np.pi * days / 365)  # Seasonal variation
    temperature = base_temp + np.random.randn(len(dates)) * 5
    
    # Other weather parameters
    humidity = 50 + 20 * np.sin(2 * np.pi * days / 365 + np.pi) + np.random.randn(len(dates)) * 10
    humidity = np.clip(humidity, 0, 100)
    
    precipitation = np.abs(np.random.randn(len(dates)) * 5)
    wind_speed = 10 + np.random.randn(len(dates)) * 3
    wind_speed = np.clip(wind_speed, 0, 50)
    
    df = pd.DataFrame({
        'Date': dates,
        'Temperature': temperature,
        'Humidity': humidity,
        'Precipitation': precipitation,
        'Wind_Speed': wind_speed
    })
    
    return df

def main():
    print("=" * 70)
    print("Step 1: Package Installation and Import")
    print("=" * 70)
    print("Required packages: pandas, numpy, matplotlib")
    print("Packages successfully imported!\n")
    
    print("=" * 70)
    print("Step 2: Load Weather Data (Using Sample Data)")
    print("=" * 70)
    df = create_sample_weather_data()
    print("Sample weather data created for 2023\n")
    
    print("=" * 70)
    print("Step 3: Explore the DataFrame")
    print("=" * 70)
    print(f"\nDataFrame Shape: {df.shape}")
    print(f"\nFirst 10 rows:")
    print(df.head(10))
    print(f"\nBasic Statistics:")
    print(df.describe())
    print(f"\nData Types:")
    print(df.dtypes)
    
    print("\n" + "=" * 70)
    print("Step 4: Plot Daily Temperature Trend")
    print("=" * 70)
    
    plt.figure(figsize=(14, 6))
    plt.plot(df['Date'], df['Temperature'], linewidth=1.5, color='red', alpha=0.7)
    
    # Add moving average
    df['Temp_MA'] = df['Temperature'].rolling(window=7).mean()
    plt.plot(df['Date'], df['Temp_MA'], linewidth=2, color='darkred', label='7-day Moving Average')
    
    plt.title('Daily Temperature Trend - 2023', fontsize=14, fontweight='bold')
    plt.xlabel('Date', fontsize=12)
    plt.ylabel('Temperature (°C)', fontsize=12)
    plt.grid(True, alpha=0.3)
    plt.legend(fontsize=11)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('/home/runner/work/CSW_Assigements/CSW_Assigements/Assignment_10/Q2_temperature.png', dpi=300)
    print("Plot saved as 'Q2_temperature.png'\n")
    
    print("=" * 70)
    print("Step 5: Add Title, Labels, and Legend")
    print("=" * 70)
    
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    
    # Temperature
    axes[0, 0].plot(df['Date'], df['Temperature'], color='red', linewidth=1)
    axes[0, 0].set_title('Temperature Trend', fontweight='bold')
    axes[0, 0].set_xlabel('Date')
    axes[0, 0].set_ylabel('Temperature (°C)')
    axes[0, 0].grid(True, alpha=0.3)
    axes[0, 0].tick_params(axis='x', rotation=45)
    
    # Humidity
    axes[0, 1].plot(df['Date'], df['Humidity'], color='blue', linewidth=1)
    axes[0, 1].set_title('Humidity Trend', fontweight='bold')
    axes[0, 1].set_xlabel('Date')
    axes[0, 1].set_ylabel('Humidity (%)')
    axes[0, 1].grid(True, alpha=0.3)
    axes[0, 1].tick_params(axis='x', rotation=45)
    
    # Precipitation
    axes[1, 0].bar(df['Date'], df['Precipitation'], color='green', alpha=0.6)
    axes[1, 0].set_title('Daily Precipitation', fontweight='bold')
    axes[1, 0].set_xlabel('Date')
    axes[1, 0].set_ylabel('Precipitation (mm)')
    axes[1, 0].grid(True, alpha=0.3, axis='y')
    axes[1, 0].tick_params(axis='x', rotation=45)
    
    # Wind Speed
    axes[1, 1].plot(df['Date'], df['Wind_Speed'], color='purple', linewidth=1)
    axes[1, 1].set_title('Wind Speed Trend', fontweight='bold')
    axes[1, 1].set_xlabel('Date')
    axes[1, 1].set_ylabel('Wind Speed (km/h)')
    axes[1, 1].grid(True, alpha=0.3)
    axes[1, 1].tick_params(axis='x', rotation=45)
    
    plt.suptitle('Weather Data Analysis - 2023', fontsize=16, fontweight='bold')
    plt.tight_layout()
    plt.savefig('/home/runner/work/CSW_Assigements/CSW_Assigements/Assignment_10/Q2_weather_analysis.png', dpi=300)
    print("Plot saved as 'Q2_weather_analysis.png'\n")
    
    print("\nWeather Summary:")
    print(f"Average Temperature: {df['Temperature'].mean():.2f}°C")
    print(f"Max Temperature: {df['Temperature'].max():.2f}°C")
    print(f"Min Temperature: {df['Temperature'].min():.2f}°C")
    print(f"Total Precipitation: {df['Precipitation'].sum():.2f}mm")
    print(f"Average Humidity: {df['Humidity'].mean():.2f}%")

if __name__ == "__main__":
    main()

# Solution for Question 2

def main():
    """Main function for Question 2"""
    # TODO: Implement solution
    pass

if __name__ == "__main__":
    main()
