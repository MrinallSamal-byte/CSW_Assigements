"""
Assignment 3 - Question 5
Question 5 for Assignment 3
"""

# Solution for Question 5

import time
import random
from functools import wraps

def timer(func):
    """
    Decorator to measure execution time of a function.
    
    Args:
        func: Function to be decorated
    
    Returns:
        Wrapper function
    """
    @wraps(func)
    def wrapper(*args, **kwargs):
        # Record start time
        start_time = time.time()
        
        # Execute the original function
        result = func(*args, **kwargs)
        
        # Record end time
        end_time = time.time()
        
        # Calculate execution time
        execution_time = end_time - start_time
        
        # Print timing information
        print(f"\nFunction '{func.__name__}' took {execution_time:.4f} seconds to execute")
        
        return result
    
    return wrapper

@timer
def random_sleep():
    """Function that sleeps for a random duration between 0.5 and 1.5 seconds."""
    sleep_duration = random.uniform(0.5, 1.5)
    print(f"Sleeping for {sleep_duration:.4f} seconds...")
    time.sleep(sleep_duration)
    print("Function completed!")
    return sleep_duration

def main():
    """Main function for Question 5"""
    print("Timer Decorator Demo")
    print("="*60)
    
    # Call the decorated function multiple times
    print("\nTest 1:")
    random_sleep()
    
    print("\n" + "="*60)
    print("\nTest 2:")
    random_sleep()
    
    print("\n" + "="*60)
    print("\nTest 3:")
    random_sleep()

if __name__ == "__main__":
    main()
