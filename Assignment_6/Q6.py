"""
Assignment 6 - Question 6
Write a Python program to demonstrate the role of the __new__ method in object L3, L4 creation, especially when working with immutable objects. Create a class that overrides __new__ to print a message, create the instance manually using object.__new__(), and then use __init__ to print another message during initialization. Also show how __new__ can be used to modify the value of an immutable object (such as an integer) at creation time. Create objects and observe how __new__ executes before __init__ and how it controls the creation of immutable types.
"""

# Solution for Question 6

class MyClass:
    """Class demonstrating __new__ method"""
    
    def __new__(cls, value):
        """Override __new__ to show it executes before __init__"""
        print(f"__new__ called with value: {value}")
        instance = object.__new__(cls)
        return instance
    
    def __init__(self, value):
        """Initialize instance"""
        print(f"__init__ called with value: {value}")
        self.value = value


class PositiveInteger(int):
    """Custom integer class that ensures value is always positive"""
    
    def __new__(cls, value):
        """Override __new__ to modify immutable integer at creation time"""
        print(f"Creating PositiveInteger with value: {value}")
        # Make value positive using abs() before creating the instance
        positive_value = abs(value)
        instance = int.__new__(cls, positive_value)
        print(f"Created PositiveInteger instance with value: {positive_value}")
        return instance


def main():
    """Main function for Question 6"""
    print("=" * 60)
    print("Demonstrating __new__ and __init__ execution order:")
    print("=" * 60)
    
    # Create object to show __new__ executes before __init__
    obj = MyClass(10)
    print(f"Object value: {obj.value}")
    
    print("\n" + "=" * 60)
    print("Demonstrating __new__ with immutable objects (integers):")
    print("=" * 60)
    
    # Create positive integer from negative value
    num1 = PositiveInteger(-50)
    print(f"num1 = {num1} (type: {type(num1).__name__})")
    
    # Create positive integer from positive value
    num2 = PositiveInteger(100)
    print(f"num2 = {num2} (type: {type(num2).__name__})")
    
    # Demonstrate that it works like an integer
    print(f"\nArithmetic operations:")
    print(f"num1 + num2 = {num1 + num2}")
    print(f"num2 - num1 = {num2 - num1}")

if __name__ == "__main__":
    main()
