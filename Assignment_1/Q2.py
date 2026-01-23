"""
Assignment 1 - Question 2
Design and implement a Python program that simulates a simple calculator using L1,L2 if-elifstatements. Theprogramshouldallowtheusertochooseanoperation:—addition,subtraction, multiplication,division,ormodulusandtheninputtwonumbers. The program should perform the selected arithmetic operation based on the user’s choiceanddisplaytheresultinaclearandreadableformat. It should also handle division and modulus by zero using conditional checks and displayanappropriatewarningmessage. Input: Operationchoice(add, sub, mul, div, mod)andtwonumbersenteredbythe user. Output: Display the result of the chosen operation or show a warning message if divisionormodulusbyzeroisattempted. Example: Enter operation (add/sub/mul/div/mod): div Enter first number: 10 Enter second number: 0 Error: Division by zero not allowed. 1Qno. Questions Learning Levels
"""

# Solution for Question 2

def main():
    """Main function for Question 2"""
    print("Simple Calculator")
    print("="*50)
    
    # Get operation choice from user
    operation = input("Enter operation (add/sub/mul/div/mod): ").lower().strip()
    
    # Validate operation choice
    valid_operations = ['add', 'sub', 'mul', 'div', 'mod']
    if operation not in valid_operations:
        print(f"Error: Invalid operation. Choose from {', '.join(valid_operations)}")
        return
    
    # Get numbers from user
    try:
        first_num = float(input("Enter first number: "))
        second_num = float(input("Enter second number: "))
    except ValueError:
        print("Error: Invalid number input. Please enter numeric values.")
        return
    
    # Perform the selected operation
    if operation == 'add':
        result = first_num + second_num
        print(f"\nResult: {first_num} + {second_num} = {result}")
    
    elif operation == 'sub':
        result = first_num - second_num
        print(f"\nResult: {first_num} - {second_num} = {result}")
    
    elif operation == 'mul':
        result = first_num * second_num
        print(f"\nResult: {first_num} × {second_num} = {result}")
    
    elif operation == 'div':
        # Check for division by zero
        if second_num == 0:
            print("\nError: Division by zero not allowed.")
        else:
            result = first_num / second_num
            print(f"\nResult: {first_num} ÷ {second_num} = {result}")
    
    elif operation == 'mod':
        # Check for modulus by zero
        if second_num == 0:
            print("\nError: Modulus by zero not allowed.")
        else:
            result = first_num % second_num
            print(f"\nResult: {first_num} % {second_num} = {result}")

if __name__ == "__main__":
    main()
