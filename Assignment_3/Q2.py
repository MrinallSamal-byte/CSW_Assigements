"""
Assignment 3 - Question 2
WriteaPythonprogramthatsimulatesabasiccommand-linecalculatorsupport- L2,L3 ingmultipleoperations(addition,subtraction,multiplication,anddivision).Thepro- gramshouldperformthefollowingtasks: • Acceptuserinputsintheformat:{operationnum1num2}(forexample,add 5
"""

# Solution for Question 2

def main():
    """Main function for Question 2"""
    print("Command-Line Calculator")
    print("="*60)
    print("Supported operations: add, sub, mul, div")
    print("Type 'exit' to quit")
    print("="*60)
    
    while True:
        # Get user input
        user_input = input("\nEnter operation (add/sub/mul/div) or 'exit' to quit: ").strip()
        
        # Check if user wants to exit
        if user_input.lower() == 'exit':
            print("Program terminated.")
            break
        
        # Parse the input
        parts = user_input.split()
        
        if len(parts) != 3:
            print("Error: Invalid format. Use: <operation> <num1> <num2>")
            continue
        
        operation, num1_str, num2_str = parts
        
        # Convert to numbers
        try:
            num1 = float(num1_str)
            num2 = float(num2_str)
        except ValueError:
            print("Error: Invalid numbers provided.")
            continue
        
        # Perform the operation
        if operation == 'add':
            result = num1 + num2
            print(f"Result: {result}")
        elif operation == 'sub':
            result = num1 - num2
            print(f"Result: {result}")
        elif operation == 'mul':
            result = num1 * num2
            print(f"Result: {result}")
        elif operation == 'div':
            if num2 == 0:
                print("Error: Division by zero is not allowed.")
            else:
                result = num1 / num2
                print(f"Result: {result}")
        else:
            print(f"Error: Unknown operation '{operation}'")

if __name__ == "__main__":
    main()
