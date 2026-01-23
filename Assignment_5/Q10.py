"""
Assignment 5 - Question 10
Write a Python program that uses the Pickling module. L2, L3 • Pickle a dictionary containing student records (name, age, grade) into a binary file. • Unpickle the data and display it. Input: {"Alice": (20, "A"), "Bob": (19, "B"), "Charlie": (21, "A")} Output: Pickled data saved successfully. Unpickled data: {'Alice': (20, 'A'), 'Bob': (19, 'B'), 'Charlie': (21, 'A')} -END-
"""

# Solution for Question 10

import pickle

def main():
    """Main function for Question 10"""
    print("Pickling Module Demo")
    print("="*60)
    
    filename = "students.pkl"
    
    # Dictionary containing student records (name: (age, grade))
    student_records = {
        "Alice": (20, "A"),
        "Bob": (19, "B"),
        "Charlie": (21, "A")
    }
    
    print("Input data:")
    print(student_records)
    
    # Pickle (serialize) the dictionary to a binary file
    with open(filename, 'wb') as file:
        pickle.dump(student_records, file)
    
    print(f"\nPickled data saved successfully to '{filename}'.")
    
    # Unpickle (deserialize) the data from the file
    with open(filename, 'rb') as file:
        unpickled_data = pickle.load(file)
    
    print(f"\nUnpickled data:")
    print(unpickled_data)
    
    # Verify data integrity
    print("\n" + "="*60)
    print("Verification:")
    print("="*60)
    
    if student_records == unpickled_data:
        print("✓ Data integrity verified!")
        print("  Original and unpickled data are identical.")
    else:
        print("✗ Data mismatch!")
    
    # Display individual student records
    print("\n" + "="*60)
    print("Student Records:")
    print("="*60)
    
    for name, (age, grade) in unpickled_data.items():
        print(f"  {name:10s}: Age = {age}, Grade = {grade}")
    
    # Show file size
    import os
    file_size = os.path.getsize(filename)
    print(f"\nPickled file size: {file_size} bytes")

if __name__ == "__main__":
    main()
