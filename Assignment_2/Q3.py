"""
Assignment 2 - Question 3
Display
"""

# Solution for Question 3

class Stack:
    """Stack data structure implementation."""
    
    def __init__(self):
        """Initialize an empty stack."""
        self.items = []
    
    def push(self, item):
        """Push an item onto the stack."""
        self.items.append(item)
    
    def pop(self):
        """Pop and return the top item from the stack."""
        if not self.is_empty():
            return self.items.pop()
        return None
    
    def peek(self):
        """Return the top item without removing it."""
        if not self.is_empty():
            return self.items[-1]
        return None
    
    def is_empty(self):
        """Check if stack is empty."""
        return len(self.items) == 0
    
    def size(self):
        """Return the number of elements in the stack."""
        return len(self.items)
    
    def display(self):
        """
        Display all elements in the stack in a formatted way.
        Shows stack from top to bottom.
        """
        print("\n" + "="*50)
        print("STACK DISPLAY")
        print("="*50)
        
        if self.is_empty():
            print("Stack is EMPTY")
        else:
            print(f"Stack size: {self.size()}")
            print(f"Top element: {self.peek()}")
            print("\nStack contents (top to bottom):")
            print("-"*50)
            
            for i in range(len(self.items) - 1, -1, -1):
                if i == len(self.items) - 1:
                    print(f"  TOP  -> | {self.items[i]} |")
                else:
                    print(f"         | {self.items[i]} |")
            
            print("-"*50)
        
        print("="*50)

def main():
    """Main function for Question 3 - Display operation"""
    print("Stack Display Operation Demo")
    print("="*50)
    
    # Create a new stack
    stack = Stack()
    
    # Display empty stack
    print("\n1. Displaying empty stack:")
    stack.display()
    
    # Push some elements
    print("\n2. Pushing elements: 10, 20, 30, 40, 50")
    elements = [10, 20, 30, 40, 50]
    for elem in elements:
        stack.push(elem)
    
    # Display stack after pushes
    print("\n3. Displaying stack after pushes:")
    stack.display()
    
    # Pop some elements
    print("\n4. Popping 2 elements...")
    stack.pop()
    stack.pop()
    
    # Display stack after pops
    print("\n5. Displaying stack after pops:")
    stack.display()
    
    # Display individual stack information
    print("\n6. Stack Information:")
    print(f"   - Is empty? {stack.is_empty()}")
    print(f"   - Size: {stack.size()}")
    print(f"   - Top element: {stack.peek()}")

if __name__ == "__main__":
    main()
