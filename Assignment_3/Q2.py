while True:
    command = input("Enter operation (add/sub/mul/div) or 'exit' to quit:\n")
    if command == "exit":
        print("Program terminated.")
        break
    
    parts = command.split()
    if len(parts) != 3:
        print("Invalid format")
        continue
    
    op, num1, num2 = parts[0], float(parts[1]), float(parts[2])
    
    if op == "add":
        print(f"Result: {num1 + num2}")
    elif op == "sub":
        print(f"Result: {num1 - num2}")
    elif op == "mul":
        print(f"Result: {num1 * num2}")
    elif op == "div":
        if num2 == 0:
            print("Error: Division by zero is not allowed.")
        else:
            print(f"Result: {num1 / num2}")
    else:
        print("Invalid operation")
