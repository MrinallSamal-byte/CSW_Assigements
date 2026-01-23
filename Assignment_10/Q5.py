"""
Assignment 10 - Question 5
Objective: To load real-world population data, process it using Pandas and NumPy, and visualize population trends using Matplotlib.
Steps: 1) Install packages 2) Load population data 3) Explore DataFrame 4) Plot population growth 5) Compare two regions
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import warnings
warnings.filterwarnings('ignore')

def create_sample_population_data():
    """
    Create sample population data for different regions.
    """
    years = list(range(1950, 2024))
    
    np.random.seed(42)
    
    # Region 1: Asia (rapid growth)
    asia_base = 1400000000
    asia_growth_rate = 0.015
    asia_pop = [int(asia_base * (1 + asia_growth_rate) ** (i - 1950) + np.random.randint(-10000000, 10000000)) 
                for i in range(1950, 2024)]
    
    # Region 2: Europe (slow growth)
    europe_base = 547000000
    europe_growth_rate = 0.003
    europe_pop = [int(europe_base * (1 + europe_growth_rate) ** (i - 1950) + np.random.randint(-5000000, 5000000)) 
                  for i in range(1950, 2024)]
    
    # Region 3: Africa (very rapid growth)
    africa_base = 230000000
    africa_growth_rate = 0.025
    africa_pop = [int(africa_base * (1 + africa_growth_rate) ** (i - 1950) + np.random.randint(-8000000, 8000000)) 
                  for i in range(1950, 2024)]
    
    # Region 4: North America (moderate growth)
    namerica_base = 172000000
    namerica_growth_rate = 0.010
    namerica_pop = [int(namerica_base * (1 + namerica_growth_rate) ** (i - 1950) + np.random.randint(-3000000, 3000000)) 
                    for i in range(1950, 2024)]
    
    df = pd.DataFrame({
        'Year': years,
        'Asia': asia_pop,
        'Europe': europe_pop,
        'Africa': africa_pop,
        'North_America': namerica_pop
    })
    
    return df

def main():
    print("=" * 70)
    print("Step 1: Package Installation and Import")
    print("=" * 70)
    print("Required packages: pandas, numpy, matplotlib")
    print("Packages successfully imported!\n")
    
    print("=" * 70)
    print("Step 2: Load Population Data (Using Sample Data)")
    print("=" * 70)
    df = create_sample_population_data()
    print("Sample population data created for 1950-2023\n")
    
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
    print("Step 4: Plot Population Growth of One Region (Asia)")
    print("=" * 70)
    
    plt.figure(figsize=(12, 6))
    plt.plot(df['Year'], df['Asia'], linewidth=2, color='red', marker='o', 
             markersize=3, label='Asia')
    plt.fill_between(df['Year'], df['Asia'], alpha=0.3, color='red')
    plt.title('Population Growth in Asia (1950-2023)', fontsize=14, fontweight='bold')
    plt.xlabel('Year', fontsize=12)
    plt.ylabel('Population', fontsize=12)
    plt.legend(fontsize=11)
    plt.grid(True, alpha=0.3)
    
    # Format y-axis to show numbers in billions
    ax = plt.gca()
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{x/1e9:.1f}B'))
    
    plt.tight_layout()
    plt.savefig('/home/runner/work/CSW_Assigements/CSW_Assigements/Assignment_10/Q5_asia_growth.png', dpi=300)
    print("Plot saved as 'Q5_asia_growth.png'\n")
    
    print("=" * 70)
    print("Step 5: Compare Population Growth of Two Regions")
    print("=" * 70)
    
    # Compare Asia and Africa
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
    
    # Absolute comparison
    ax1.plot(df['Year'], df['Asia'], linewidth=2, label='Asia', color='red')
    ax1.plot(df['Year'], df['Africa'], linewidth=2, label='Africa', color='green')
    ax1.set_title('Population Comparison: Asia vs Africa', fontsize=14, fontweight='bold')
    ax1.set_xlabel('Year', fontsize=12)
    ax1.set_ylabel('Population', fontsize=12)
    ax1.legend(fontsize=11)
    ax1.grid(True, alpha=0.3)
    ax1.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{x/1e9:.1f}B'))
    
    # Growth rate comparison (normalized to 1950 = 100)
    asia_normalized = (df['Asia'] / df['Asia'].iloc[0]) * 100
    africa_normalized = (df['Africa'] / df['Africa'].iloc[0]) * 100
    
    ax2.plot(df['Year'], asia_normalized, linewidth=2, label='Asia', color='red')
    ax2.plot(df['Year'], africa_normalized, linewidth=2, label='Africa', color='green')
    ax2.set_title('Population Growth Rate (1950 = 100)', fontsize=14, fontweight='bold')
    ax2.set_xlabel('Year', fontsize=12)
    ax2.set_ylabel('Index (1950 = 100)', fontsize=12)
    ax2.legend(fontsize=11)
    ax2.grid(True, alpha=0.3)
    ax2.axhline(y=100, color='k', linestyle='--', linewidth=0.5)
    
    plt.tight_layout()
    plt.savefig('/home/runner/work/CSW_Assigements/CSW_Assigements/Assignment_10/Q5_comparison.png', dpi=300)
    print("Plot saved as 'Q5_comparison.png'\n")
    
    # Compare all regions
    plt.figure(figsize=(14, 7))
    plt.plot(df['Year'], df['Asia'], linewidth=2, label='Asia', marker='o', markersize=2)
    plt.plot(df['Year'], df['Europe'], linewidth=2, label='Europe', marker='s', markersize=2)
    plt.plot(df['Year'], df['Africa'], linewidth=2, label='Africa', marker='^', markersize=2)
    plt.plot(df['Year'], df['North_America'], linewidth=2, label='North America', marker='d', markersize=2)
    
    plt.title('Global Population Growth by Region (1950-2023)', fontsize=14, fontweight='bold')
    plt.xlabel('Year', fontsize=12)
    plt.ylabel('Population', fontsize=12)
    plt.legend(fontsize=11, loc='upper left')
    plt.grid(True, alpha=0.3)
    plt.gca().yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{x/1e9:.1f}B'))
    
    plt.tight_layout()
    plt.savefig('/home/runner/work/CSW_Assigements/CSW_Assigements/Assignment_10/Q5_all_regions.png', dpi=300)
    print("Plot saved as 'Q5_all_regions.png'\n")
    
    print("\nPopulation Summary (2023):")
    print(f"Asia: {df['Asia'].iloc[-1]:,}")
    print(f"Europe: {df['Europe'].iloc[-1]:,}")
    print(f"Africa: {df['Africa'].iloc[-1]:,}")
    print(f"North America: {df['North_America'].iloc[-1]:,}")
    
    print("\nGrowth since 1950:")
    print(f"Asia: {((df['Asia'].iloc[-1] / df['Asia'].iloc[0] - 1) * 100):.1f}%")
    print(f"Europe: {((df['Europe'].iloc[-1] / df['Europe'].iloc[0] - 1) * 100):.1f}%")
    print(f"Africa: {((df['Africa'].iloc[-1] / df['Africa'].iloc[0] - 1) * 100):.1f}%")
    print(f"North America: {((df['North_America'].iloc[-1] / df['North_America'].iloc[0] - 1) * 100):.1f}%")

if __name__ == "__main__":
    main()

# Solution for Question 5

def main():
    """Main function for Question 5"""
    # TODO: Implement solution
    pass

if __name__ == "__main__":
    main()
