def sales_report(*args, **kwargs):
    total_sales = sum(args)
    print(f"Total Sales Amount: {total_sales}")
    print(f"Number of Extra Information Items: {len(kwargs)}")
    print("Extra Information Provided:")
    for key, value in kwargs.items():
        print(f"{key}: {value}")

sales_report(5000, 3500, 4000, Name="John Doe", Date="2025-11-01", Location="Bhubaneswar")
