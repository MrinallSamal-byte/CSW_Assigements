"""
Assignment 3 - Question 3
• Supportthefollowingoperations: add,sub,mul,div. • Provideanoptiontoexittheprogramwiththecommandexit. • Printtheresultofeachcalculationimmediatelyafterexecution. ExampleOutput: Enter operation (add/sub/mul/div) or ’exit’ to quit: add 5 3 Result: 8 div 10 0 Error: Division by zero is not allowed. mul 4 6 Result: 24 exit Program terminated. 1Q3. CreateaPythonprogramthatdemonstratesadvancedtupleassignmentwithmul- L1,L2 tiplefeatures. Theprogramshouldperformthefollowingtasks: • Prompttheusertoenteralistofintegersseparatedbyspaces. • Use tuple unpacking to extract the first two numbers as individual variables andtherestintoalistusingthestarredexpression. • Swapthefirsttwonumbersusingtupleassignment. • Computeandprintthesumoftheremainingnumbers. • Demonstrateunpackingwherethestarredvariableappearsinthemiddle(e.g., first,middle,last)anddisplaythevaluesassigned. ExampleOutput: Enter integers separated by spaces: 10 20 30 40 50 First number: 10 Second number: 20 Remaining numbers: [30, 40, 50] After swapping: First: 20, Second: 10 Sum of remaining numbers: 120 Unpacking Example: First: 10 Middle: [20, 30, 40] Last: 50
"""

# Solution for Question 3

def main():
    """Main function for Question 3"""
    print("Advanced Tuple Assignment with Multiple Features")
    print("="*60)
    
    # Prompt user to enter a list of integers
    user_input = input("Enter integers separated by spaces: ")
    numbers = list(map(int, user_input.split()))
    
    if len(numbers) < 2:
        print("Error: Please enter at least 2 numbers.")
        return
    
    # Extract first two numbers and rest using starred expression
    first, second, *remaining = numbers
    
    print(f"\nFirst number: {first}")
    print(f"Second number: {second}")
    print(f"Remaining numbers: {remaining}")
    
    # Swap first two numbers using tuple assignment
    first, second = second, first
    
    print(f"\nAfter swapping: First: {first}, Second: {second}")
    
    # Compute sum of remaining numbers
    sum_remaining = sum(remaining)
    print(f"Sum of remaining numbers: {sum_remaining}")
    
    # Demonstrate unpacking with starred variable in the middle
    if len(numbers) >= 3:
        print("\n" + "="*60)
        print("Unpacking Example (starred in middle):")
        print("="*60)
        first_val, *middle_vals, last_val = numbers
        print(f"First: {first_val}")
        print(f"Middle: {middle_vals}")
        print(f"Last: {last_val}")
    else:
        print("\nNot enough numbers to demonstrate middle unpacking.")

if __name__ == "__main__":
    main()
