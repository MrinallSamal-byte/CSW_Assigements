"""
Assignment 6 - Question 4
Write a Python program that defines a Car class with two attributes, make and model, L2, L3 and initialize them using a parameterized constructor (__init__(self, v1, v2)). Include getter and setter methods to access and modify these values. In the main part of the program, create two Car objects, one initialized with valid values and another initialized with None, display their details using the getter methods, then update the second object using the setter methods, and print the updated result.
"""

# Solution for Question 4

class Car:
    """Class to represent a car with make and model"""
    
    def __init__(self, v1, v2):
        """Initialize car with make and model"""
        self.make = v1
        self.model = v2
    
    # Getter methods
    def get_make(self):
        """Get the make of the car"""
        return self.make
    
    def get_model(self):
        """Get the model of the car"""
        return self.model
    
    # Setter methods
    def set_make(self, make):
        """Set the make of the car"""
        self.make = make
    
    def set_model(self, model):
        """Set the model of the car"""
        self.model = model
    
    def display(self):
        """Display car details"""
        print(f"Make: {self.make}, Model: {self.model}")


def main():
    """Main function for Question 4"""
    # Create two Car objects
    car1 = Car("Toyota", "Camry")
    car2 = Car(None, None)
    
    # Display details using getter methods
    print("Car 1 Details:")
    print(f"Make: {car1.get_make()}, Model: {car1.get_model()}")
    
    print("\nCar 2 Details (before update):")
    print(f"Make: {car2.get_make()}, Model: {car2.get_model()}")
    
    # Update second car using setter methods
    car2.set_make("Honda")
    car2.set_model("Accord")
    
    # Display updated details
    print("\nCar 2 Details (after update):")
    print(f"Make: {car2.get_make()}, Model: {car2.get_model()}")

if __name__ == "__main__":
    main()
