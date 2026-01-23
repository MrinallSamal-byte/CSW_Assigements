"""
Assignment 3 - Question 1
WriteaPythonprogramthatdemonstratestheuseof multipleassignmentandtu- L1,L2 pleunpackingshortcuts. Theprogramshouldperformthefollowingtasks: • Prompttheusertoenterthreenumbersseparatedbyspaces. • Useasingle-lineassignmenttostoreeachnumberinitsownvariable(x,y,z). • Swapthevaluesof yandzinonelineusingtupleunpacking. • Print the values of x, y, and z before and after the swap to show the effect of theshortcut. ExampleOutput: User input: 5 6 7 Before swapping: x = 5, y = 6, z = 7 After swapping: x = 5, y = 7, z = 6
"""

# Solution for Question 1

def main():
    """Main function for Question 1"""
    print("Multiple Assignment and Tuple Unpacking Demo")
    print("="*60)
    
    # Prompt user to enter three numbers
    user_input = input("Enter three numbers separated by spaces: ")
    
    # Single-line assignment using tuple unpacking
    x, y, z = map(int, user_input.split())
    
    # Print values before swapping
    print(f"\nBefore swapping: x = {x}, y = {y}, z = {z}")
    
    # Swap y and z in one line using tuple unpacking
    y, z = z, y
    
    # Print values after swapping
    print(f"After swapping:  x = {x}, y = {y}, z = {z}")

if __name__ == "__main__":
    main()
