#!/usr/bin/env python3
"""
Test runner for Assignment 7 - All Questions
This script runs all solutions and displays their output
"""

import importlib
import sys

def run_question(question_num):
    """Run a specific question and display results"""
    print("\n" + "=" * 60)
    print(f"RUNNING QUESTION {question_num}")
    print("=" * 60)
    
    try:
        module = importlib.import_module(f"Q{question_num}")
        module.main()
    except Exception as e:
        print(f"Error running Q{question_num}: {e}")
        import traceback
        traceback.print_exc()
    
    print("\n")

def main():
    """Main test runner"""
    print("\n")
    print("*" * 60)
    print("Assignment 7 - Random and Statistics")
    print("Testing All Solutions")
    print("*" * 60)
    
    # Run all questions
    for i in range(1, 9):
        run_question(i)
        
    print("=" * 60)
    print("ALL TESTS COMPLETED")
    print("=" * 60)

if __name__ == "__main__":
    main()
