class Stack:
    def __init__(self):
        self.items = []
    
    def push(self, x):
        self.items.append(x)
    
    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        return None
    
    def is_empty(self):
        return len(self.items) == 0
    
    def display(self):
        print(self.items)
    
    def evaluate_rpn(self, expression):
        tokens = expression.split()
        for token in tokens:
            if token in "+-*/":
                b = self.pop()
                a = self.pop()
                if token == '+':
                    self.push(a + b)
                elif token == '-':
                    self.push(a - b)
                elif token == '*':
                    self.push(a * b)
                elif token == '/':
                    self.push(a / b)
            else:
                self.push(float(token))
        return self.pop()

stack = Stack()
while True:
    print("\n1. Push\n2. Pop\n3. Display\n4. Evaluate RPN\n5. Exit")
    choice = int(input("Enter choice: "))
    if choice == 1:
        x = int(input("Enter value: "))
        stack.push(x)
    elif choice == 2:
        print(f"Popped: {stack.pop()}")
    elif choice == 3:
        stack.display()
    elif choice == 4:
        expr = input("Enter RPN Expression: ")
        print(f"Result: {int(stack.evaluate_rpn(expr))}")
    elif choice == 5:
        break
