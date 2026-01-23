"""
Assignment 6 - Question 5
Write a Python program to create an Image class with attributes imageWidth, L2, L4 imageHeight, and colorCode. The class should include a constructor (__init__) to initialize these values, setter methods to update them, getter methods to retrieve them, and an overridden __str__ method to display the image details in a readable format. Create two objects of the Image class, one using a default constructor and another using a parameterized constructor, and print the details of both objects.Q6. Write a Python program to demonstrate the role of the __new__ method in object L3, L4 creation, especially when working with immutable objects. Create a class that overrides __new__ to print a message, create the instance manually using object.__new__(), and then use __init__ to print another message during initialization. Also show how __new__ can be used to modify the value of an immutable object (such as an integer) at creation time. Create objects and observe how __new__ executes before __init__ and how it controls the creation of immutable types.
"""

# Solution for Question 5

class Image:
    """Class to represent an image with width, height, and color code"""
    
    def __init__(self, imageWidth=0, imageHeight=0, colorCode="RGB"):
        """Initialize image with width, height, and color code (with defaults)"""
        self.imageWidth = imageWidth
        self.imageHeight = imageHeight
        self.colorCode = colorCode
    
    # Getter methods
    def get_width(self):
        """Get image width"""
        return self.imageWidth
    
    def get_height(self):
        """Get image height"""
        return self.imageHeight
    
    def get_color_code(self):
        """Get color code"""
        return self.colorCode
    
    # Setter methods
    def set_width(self, width):
        """Set image width"""
        self.imageWidth = width
    
    def set_height(self, height):
        """Set image height"""
        self.imageHeight = height
    
    def set_color_code(self, colorCode):
        """Set color code"""
        self.colorCode = colorCode
    
    def __str__(self):
        """Return string representation of image details"""
        return f"Image[Width: {self.imageWidth}px, Height: {self.imageHeight}px, Color Code: {self.colorCode}]"


def main():
    """Main function for Question 5"""
    # Create image object using default constructor
    image1 = Image()
    
    # Create image object using parameterized constructor
    image2 = Image(1920, 1080, "RGBA")
    
    # Print details of both objects
    print("Image 1 (Default Constructor):")
    print(image1)
    
    print("\nImage 2 (Parameterized Constructor):")
    print(image2)

if __name__ == "__main__":
    main()
