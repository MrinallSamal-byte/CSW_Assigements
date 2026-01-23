def filter_high_sales(sales, threshold):
    for sale in sales:
        if sale >= threshold:
            yield sale

daily_sales = [250, 800, 450, 1200, 600]
threshold = 500
print(f"Daily Sales: {daily_sales}")
print(f"Threshold: {threshold}")
print("High Sales:")
for sale in filter_high_sales(daily_sales, threshold):
    print(sale)
