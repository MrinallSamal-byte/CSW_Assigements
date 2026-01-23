"""
Assignment 2 - Question 2
Pop
"""

# Solution for Question 2

class Stack:
    """Stack data structure implementation."""
    
    def __init__(self):
        """Initialize an empty stack."""
        self.items = []
    
    def push(self, item):
        """Push an item onto the stack."""
        self.items.append(item)
        print(f"Pushed {item} onto stack")
    
    def pop(self):
        """
        Pop and return the top item from the stack.
        
        Returns:
            The top element, or None if stack is empty
        """
        if self.is_empty():
            print("Error: Cannot pop from empty stack (Stack Underflow)")
            return None
        else:
            item = self.items.pop()
            print(f"Popped {item} from stack")
            return item
    
    def is_empty(self):
        """Check if stack is empty."""
        return len(self.items) == 0
    
    def display(self):
        """Display all elements in the stack."""
        if self.is_empty():
            print("Stack is empty")
        else:
            print("Stack elements (top to bottom):", self.items[::-1])

def main():
    """Main function for Question 2 - Pop operation"""
    print("Stack Pop Operation Demo")
    print("="*50)
    
    # Create a new stack and push some elements
    stack = Stack()
    stack.push(10)
    stack.push(20)
    stack.push(30)
    stack.push(40)
    
    print("\nStack after push operations:")
    stack.display()
    
    print("\n" + "="*50)
    print("Performing pop operations:")
    print("="*50)
    
    # Demonstrate pop operations
    stack.pop()
    stack.pop()
    
    print("\nStack after pop operations:")
    stack.display()
    
    # Try to pop from nearly empty stack
    stack.pop()
    stack.pop()
    
    print("\nStack after all pops:")
    stack.display()
    
    # Try to pop from empty stack
    print("\nTrying to pop from empty stack:")
    stack.pop()

if __name__ == "__main__":
    main()
