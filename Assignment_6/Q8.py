"""
Assignment 6 - Question 8
Design a Product class with name, price, and quantity attributes. Implement a class L2, L4 variable total_products_sold that keeps track of the total number of products sold across all instances. Create an instance method sell_product(amount) that decrements the quantity and increments total_products_sold. Also, implement a class method get_total_products_sold() that returns the value of total_products_sold.
"""

# Solution for Question 8

class Product:
    """Class to represent a product with tracking of total sales"""
    
    # Class variable to track total products sold across all instances
    total_products_sold = 0
    
    def __init__(self, name, price, quantity):
        """Initialize product with name, price, and quantity"""
        self.name = name
        self.price = price
        self.quantity = quantity
    
    def sell_product(self, amount):
        """Sell specified amount of product"""
        if amount <= 0:
            print(f"Invalid amount: {amount}")
            return False
        
        if amount > self.quantity:
            print(f"Cannot sell {amount} units of {self.name}. Only {self.quantity} available.")
            return False
        
        # Decrement quantity and increment total_products_sold
        self.quantity -= amount
        Product.total_products_sold += amount
        print(f"Sold {amount} units of {self.name}. Remaining quantity: {self.quantity}")
        return True
    
    @classmethod
    def get_total_products_sold(cls):
        """Class method to get total products sold across all instances"""
        return cls.total_products_sold
    
    def display(self):
        """Display product details"""
        print(f"Product: {self.name}, Price: ${self.price:.2f}, Quantity: {self.quantity}")


def main():
    """Main function for Question 8"""
    print("Product Sales Tracking System")
    print("=" * 60)
    
    # Create product objects
    product1 = Product("Laptop", 999.99, 50)
    product2 = Product("Mouse", 25.99, 100)
    product3 = Product("Keyboard", 75.50, 75)
    
    # Display initial product details
    print("\nInitial Product Inventory:")
    product1.display()
    product2.display()
    product3.display()
    
    print(f"\nTotal products sold initially: {Product.get_total_products_sold()}")
    
    # Sell products
    print("\n" + "=" * 60)
    print("Selling Products:")
    print("=" * 60)
    product1.sell_product(10)
    product2.sell_product(25)
    product3.sell_product(15)
    product1.sell_product(5)
    
    # Display updated inventory
    print("\n" + "=" * 60)
    print("Updated Product Inventory:")
    print("=" * 60)
    product1.display()
    product2.display()
    product3.display()
    
    # Display total products sold
    print("\n" + "=" * 60)
    print(f"Total products sold across all products: {Product.get_total_products_sold()}")
    print("=" * 60)

if __name__ == "__main__":
    main()
