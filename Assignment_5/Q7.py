"""
Assignment 5 - Question 7
Question 7 for Assignment 5
"""

# Solution for Question 7

import struct

def main():
    """Main function for Question 7"""
    print("Binary Read/Write with struct Module")
    print("="*60)
    
    filename = "integers.bin"
    
    # List of integers to write
    integers = [10, 20, 30, 40, 50]
    
    print(f"Input integers: {integers}")
    
    # Write integers to binary file
    with open(filename, 'wb') as file:
        for num in integers:
            # Pack each integer as a 4-byte integer (format 'i')
            packed_data = struct.pack('i', num)
            file.write(packed_data)
    
    print(f"\nIntegers written to binary file '{filename}' successfully.")
    
    # Read integers back from binary file
    read_integers = []
    
    with open(filename, 'rb') as file:
        while True:
            # Read 4 bytes (size of one integer)
            data = file.read(4)
            
            if not data:
                break
            
            # Unpack the integer
            num = struct.unpack('i', data)[0]
            read_integers.append(num)
    
    print(f"\nIntegers read from file: {read_integers}")
    
    # Verify correctness
    if integers == read_integers:
        print("\n✓ Data integrity verified! Read data matches written data.")
    else:
        print("\n✗ Data mismatch!")
    
    # Show file size
    import os
    file_size = os.path.getsize(filename)
    print(f"\nFile size: {file_size} bytes")
    print(f"Expected size: {len(integers) * 4} bytes (5 integers × 4 bytes each)")

if __name__ == "__main__":
    main()
