def generate_bill(item, price, quantity=1, discount=0, tax_rate=0.05):
    subtotal = price * quantity
    discount_amount = subtotal * (discount / 100)
    discounted_price = subtotal - discount_amount
    tax_amount = discounted_price * tax_rate
    total = discounted_price + tax_amount
    
    print(f"Item: {item}, Quantity: {quantity}, Price: {price}, Discount: {discount}%, Tax: {tax_rate*100}%")
    print(f"Total Bill: {total}")

generate_bill("Laptop", 50000)
generate_bill("Laptop", 50000, 2)
generate_bill("Laptop", 50000, discount=10, tax_rate=0.05)
generate_bill("Laptop", 50000, 2, 10, 0.05)
