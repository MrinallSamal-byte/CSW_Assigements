"""
Assignment 8 - Question 7
Develop a matrix-based guessing game in which the matrix size is specified by the user. For each row of the matrix, the system randomly chooses a hidden number. The user repeatedly inputs guesses for each row until the correct number is guessed. Determine and report the number of trials taken for each row to achieve a correct guess.
"""

import numpy as np

def matrix_guessing_game():
    """
    Matrix-based guessing game where user guesses hidden numbers for each row.
    """
    try:
        rows = int(input("Enter number of rows: "))
        cols = int(input("Enter number of columns: "))
        
        if rows <= 0 or cols <= 0:
            print("Error: Matrix dimensions must be positive integers")
            return
        
        # Generate random hidden numbers for each row (between 1 and 100)
        hidden_numbers = np.random.randint(1, 101, size=rows)
        trials = np.zeros(rows, dtype=int)
        
        print(f"\nMatrix size: {rows} x {cols}")
        print("A hidden number has been chosen for each row (between 1 and 100)")
        print("Try to guess the number for each row!\n")
        
        for row in range(rows):
            print(f"\n--- Row {row + 1} ---")
            guessed = False
            
            while not guessed:
                try:
                    guess = int(input(f"Enter your guess for row {row + 1}: "))
                    trials[row] += 1
                    
                    if guess == hidden_numbers[row]:
                        print(f"Correct! You guessed it in {trials[row]} trial(s)!")
                        guessed = True
                    elif guess < hidden_numbers[row]:
                        print("Too low! Try again.")
                    else:
                        print("Too high! Try again.")
                        
                except ValueError:
                    print("Invalid input. Please enter a number.")
        
        print("\n" + "="*50)
        print("Game Over! Summary:")
        for i in range(rows):
            print(f"Row {i + 1}: {trials[i]} trial(s) - Hidden number was {hidden_numbers[i]}")
        print(f"\nTotal trials: {np.sum(trials)}")
        print(f"Average trials per row: {np.mean(trials):.2f}")
        
    except ValueError:
        print("Invalid input. Please enter valid numbers.")
    except KeyboardInterrupt:
        print("\n\nGame interrupted by user.")

if __name__ == "__main__":
    matrix_guessing_game()

# Solution for Question 7

def main():
    """Main function for Question 7"""
    # TODO: Implement solution
    pass

if __name__ == "__main__":
    main()
