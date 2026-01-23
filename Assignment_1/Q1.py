"""
Assignment 1 - Question 1
Define a Python function named generate bill(item, price, quantity=1, L2,L3 discount=0, tax rate=0.05)thatcalculatesandprintsthefinalpayableamount forapurchaseditemafterapplyingthediscountandaddingtax.Thefunctionshould usedefaultargumentsforquantity,discount,andtaxrate. Thefunctionshouldperformthefollowingsteps: • Computethesubtotal=price×quantity. • Applyadiscountpercentageonthesubtotal. • Applyatax(default=5%)onthediscountedamount. • Printadetailedbillsummaryshowingitemname,quantity,price,discount,tax, andtotalamount. Callthefunctionindifferentways: i. Usingonlytherequiredarguments(itemandprice). ii. Providingacustomquantitywhilekeepingdefaultdiscountandtax. iii. Usingnamedargumentsfordiscountandtaxwhilekeepingdefaultquantity. iv. Providingallargumentsexplicitly. Example: Item: Laptop, Quantity: 2, Price: 50000, Discount: 10%, Tax: 5% Total Bill: 94500.0
"""

# Solution for Question 1

def generate_bill(item, price, quantity=1, discount=0, tax_rate=0.05):
    """
    Calculate and print the final payable amount for a purchased item.
    
    Args:
        item: Name of the item
        price: Price per unit
        quantity: Number of items (default=1)
        discount: Discount percentage (default=0)
        tax_rate: Tax rate (default=0.05 or 5%)
    """
    # Compute subtotal
    subtotal = price * quantity
    
    # Apply discount
    discount_amount = subtotal * (discount / 100)
    amount_after_discount = subtotal - discount_amount
    
    # Apply tax
    tax_amount = amount_after_discount * tax_rate
    total_amount = amount_after_discount + tax_amount
    
    # Print detailed bill summary
    print(f"\n{'='*50}")
    print(f"BILL SUMMARY")
    print(f"{'='*50}")
    print(f"Item Name       : {item}")
    print(f"Quantity        : {quantity}")
    print(f"Price per Unit  : {price}")
    print(f"Subtotal        : {subtotal}")
    print(f"Discount        : {discount}% (-{discount_amount})")
    print(f"Tax             : {tax_rate*100}% (+{tax_amount})")
    print(f"{'='*50}")
    print(f"TOTAL AMOUNT    : {total_amount}")
    print(f"{'='*50}\n")
    
    return total_amount

def main():
    """Main function for Question 1"""
    print("Testing generate_bill function with different argument patterns:\n")
    
    # i. Using only required arguments
    print("i. Using only required arguments (item and price):")
    generate_bill("Book", 500)
    
    # ii. Providing custom quantity while keeping default discount and tax
    print("\nii. Providing custom quantity:")
    generate_bill("Pen", 20, 5)
    
    # iii. Using named arguments for discount and tax while keeping default quantity
    print("\niii. Using named arguments for discount and tax:")
    generate_bill("Mouse", 800, discount=15, tax_rate=0.08)
    
    # iv. Providing all arguments explicitly
    print("\niv. Providing all arguments explicitly:")
    generate_bill("Laptop", 50000, 2, 10, 0.05)

if __name__ == "__main__":
    main()
