"""
Assignment 10 - Question 3
Objective: To load real-world sales data, process it using Pandas and NumPy, and visualize sales trends using Matplotlib.
Steps: 1) Install packages 2) Load sales data 3) Explore DataFrame 4) Plot sales trend 5) Identify highest sales month
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import warnings
warnings.filterwarnings('ignore')

def create_sample_sales_data():
    """
    Create sample sales data for demonstration.
    """
    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 
              'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    
    np.random.seed(42)
    
    # Sales for different products
    product_a = [15000 + i * 1000 + np.random.randint(-2000, 3000) for i in range(12)]
    product_b = [12000 + i * 800 + np.random.randint(-1500, 2500) for i in range(12)]
    product_c = [18000 + i * 1200 + np.random.randint(-2500, 3500) for i in range(12)]
    
    df = pd.DataFrame({
        'Month': months,
        'Product_A': product_a,
        'Product_B': product_b,
        'Product_C': product_c
    })
    
    df['Total_Sales'] = df['Product_A'] + df['Product_B'] + df['Product_C']
    
    return df

def main():
    print("=" * 70)
    print("Step 1: Package Installation and Import")
    print("=" * 70)
    print("Required packages: pandas, numpy, matplotlib")
    print("Packages successfully imported!\n")
    
    print("=" * 70)
    print("Step 2: Load Sales Data (Using Sample Data)")
    print("=" * 70)
    df = create_sample_sales_data()
    print("Sample sales data created for 2023\n")
    
    print("=" * 70)
    print("Step 3: Explore the DataFrame")
    print("=" * 70)
    print(f"\nDataFrame Shape: {df.shape}")
    print(f"\nSales Data:")
    print(df)
    print(f"\nBasic Statistics:")
    print(df.describe())
    
    print("\n" + "=" * 70)
    print("Step 4: Plot Sales Trend")
    print("=" * 70)
    
    plt.figure(figsize=(14, 6))
    
    x = np.arange(len(df['Month']))
    width = 0.25
    
    plt.bar(x - width, df['Product_A'], width, label='Product A', color='skyblue')
    plt.bar(x, df['Product_B'], width, label='Product B', color='lightcoral')
    plt.bar(x + width, df['Product_C'], width, label='Product C', color='lightgreen')
    
    plt.xlabel('Month', fontsize=12)
    plt.ylabel('Sales ($)', fontsize=12)
    plt.title('Monthly Sales by Product - 2023', fontsize=14, fontweight='bold')
    plt.xticks(x, df['Month'])
    plt.legend(fontsize=11)
    plt.grid(True, alpha=0.3, axis='y')
    plt.tight_layout()
    plt.savefig('/home/runner/work/CSW_Assigements/CSW_Assigements/Assignment_10/Q3_sales_by_product.png', dpi=300)
    print("Plot saved as 'Q3_sales_by_product.png'\n")
    
    # Plot total sales trend
    plt.figure(figsize=(12, 6))
    plt.plot(df['Month'], df['Total_Sales'], marker='o', linewidth=2, 
             markersize=8, color='blue', label='Total Sales')
    plt.fill_between(range(len(df['Month'])), df['Total_Sales'], alpha=0.3, color='blue')
    plt.xlabel('Month', fontsize=12)
    plt.ylabel('Total Sales ($)', fontsize=12)
    plt.title('Monthly Total Sales Trend - 2023', fontsize=14, fontweight='bold')
    plt.legend(fontsize=11)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('/home/runner/work/CSW_Assigements/CSW_Assigements/Assignment_10/Q3_total_sales.png', dpi=300)
    print("Plot saved as 'Q3_total_sales.png'\n")
    
    print("=" * 70)
    print("Step 5: Identify the Month with Highest Sales")
    print("=" * 70)
    
    max_sales_idx = df['Total_Sales'].idxmax()
    max_sales_month = df.loc[max_sales_idx, 'Month']
    max_sales_value = df.loc[max_sales_idx, 'Total_Sales']
    
    print(f"\nHighest Sales Month: {max_sales_month}")
    print(f"Total Sales in {max_sales_month}: ${max_sales_value:,.2f}")
    
    # Plot with highlight
    plt.figure(figsize=(12, 6))
    colors = ['red' if i == max_sales_idx else 'steelblue' for i in range(len(df))]
    plt.bar(df['Month'], df['Total_Sales'], color=colors, alpha=0.7)
    plt.xlabel('Month', fontsize=12)
    plt.ylabel('Total Sales ($)', fontsize=12)
    plt.title(f'Monthly Sales - Highest in {max_sales_month}', fontsize=14, fontweight='bold')
    plt.grid(True, alpha=0.3, axis='y')
    plt.tight_layout()
    plt.savefig('/home/runner/work/CSW_Assigements/CSW_Assigements/Assignment_10/Q3_highest_month.png', dpi=300)
    print("Plot saved as 'Q3_highest_month.png'\n")
    
    print("\nSales Summary:")
    print(f"Total Annual Sales: ${df['Total_Sales'].sum():,.2f}")
    print(f"Average Monthly Sales: ${df['Total_Sales'].mean():,.2f}")
    print(f"Lowest Sales: {df.loc[df['Total_Sales'].idxmin(), 'Month']} - ${df['Total_Sales'].min():,.2f}")

if __name__ == "__main__":
    main()

# Solution for Question 3

def main():
    """Main function for Question 3"""
    # TODO: Implement solution
    pass

if __name__ == "__main__":
    main()
