"""
Assignment 3 - Question 6
WriteaPythongeneratorfunctioncalledfilter high salesthattakesalistofdaily L2,L3 salesamountsandathresholdvalue. • The function should yield only those sales amounts that are greater than or equaltothegiventhreshold. • Demonstrate this generator by providing it with a list of sales and printing all highsales(e.g.,salesabove$500). ExampleOutput: Daily Sales: [250, 800, 450, 1200, 600] Threshold: 500 High Sales: 800 1200 600
"""

# Solution for Question 6

def filter_high_sales(sales_list, threshold):
    """
    Generator function to yield sales amounts greater than or equal to threshold.
    
    Args:
        sales_list: List of daily sales amounts
        threshold: Minimum sales threshold
    
    Yields:
        Sales amounts >= threshold
    """
    for sale in sales_list:
        if sale >= threshold:
            yield sale

def main():
    """Main function for Question 6"""
    print("High Sales Filter Generator")
    print("="*60)
    
    # Sample daily sales data
    daily_sales = [250, 800, 450, 1200, 600, 350, 950]
    threshold = 500
    
    print(f"\nDaily Sales: {daily_sales}")
    print(f"Threshold: {threshold}")
    
    # Use the generator to filter high sales
    print("\nHigh Sales:")
    for sale in filter_high_sales(daily_sales, threshold):
        print(f"  ${sale}")
    
    # Alternative: Get all high sales as a list
    high_sales_list = list(filter_high_sales(daily_sales, threshold))
    print(f"\nHigh Sales List: {high_sales_list}")
    print(f"Number of high sales: {len(high_sales_list)}")
    print(f"Total high sales amount: ${sum(high_sales_list)}")

if __name__ == "__main__":
    main()
