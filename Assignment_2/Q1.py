"""
Assignment 2 - Question 1
Push
"""

# Solution for Question 1

class Stack:
    """Stack data structure implementation."""
    
    def __init__(self):
        """Initialize an empty stack."""
        self.items = []
    
    def push(self, item):
        """
        Push an item onto the stack.
        
        Args:
            item: Element to push onto stack
        """
        self.items.append(item)
        print(f"Pushed {item} onto stack")
    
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
    """Main function for Question 1 - Push operation"""
    print("Stack Push Operation Demo")
    print("="*50)
    
    # Create a new stack
    stack = Stack()
    
    # Demonstrate push operations
    stack.push(10)
    stack.push(20)
    stack.push(30)
    stack.push(40)
    stack.push(50)
    
    print("\nFinal stack state:")
    stack.display()

if __name__ == "__main__":
    main()
