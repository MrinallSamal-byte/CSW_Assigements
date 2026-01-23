import sys

try:
    numbers = [float(arg) for arg in sys.argv[1:]]
    print(f"Sum of numbers: {sum(numbers)}")
except ValueError as e:
    for arg in sys.argv[1:]:
        try:
            float(arg)
        except ValueError:
            print(f"Error: Invalid input '{arg}'. Please enter only numbers.")
            break
