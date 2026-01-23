"""
Assignment 5 - Question 8
Write a Python program to compare storing fixed-length vs. variable-length strings L2, L3 in a file. • Save a string in fixed length (20 characters padded with spaces). • Save another string in variable length. Read both back and explain the storage difference. Input: String: "Python" Output: Fixed length storage: 'Python ' (20 bytes) Variable length storage: 'Python' (6 bytes).
"""

# Solution for Question 8

import struct

def main():
    """Main function for Question 8"""
    print("Fixed-Length vs Variable-Length String Storage")
    print("="*60)
    
    filename = "string_storage.bin"
    test_string = "Python"
    fixed_length = 20
    
    print(f"Input string: '{test_string}'")
    print(f"String length: {len(test_string)} characters")
    
    # Write both fixed-length and variable-length strings
    with open(filename, 'wb') as file:
        # Fixed-length storage: Pad with spaces to 20 characters
        fixed_str = test_string.ljust(fixed_length)
        file.write(fixed_str.encode('utf-8'))
        
        # Variable-length storage: Just the string
        file.write(test_string.encode('utf-8'))
    
    print("\n" + "="*60)
    print("Writing Complete")
    print("="*60)
    
    # Read both back
    with open(filename, 'rb') as file:
        # Read fixed-length string (20 bytes)
        fixed_read = file.read(fixed_length).decode('utf-8')
        
        # Read variable-length string (remaining bytes)
        var_read = file.read().decode('utf-8')
    
    print("\nFixed length storage:")
    print(f"  Value: '{fixed_read}'")
    print(f"  Length: {len(fixed_read)} characters")
    print(f"  Storage: {fixed_length} bytes")
    
    print("\nVariable length storage:")
    print(f"  Value: '{var_read}'")
    print(f"  Length: {len(var_read)} characters")
    print(f"  Storage: {len(var_read)} bytes")
    
    print("\n" + "="*60)
    print("Storage Difference Explanation:")
    print("="*60)
    print("• Fixed-length: Uses fixed space (20 bytes) regardless of actual content")
    print("  - Wastes space if string is shorter")
    print("  - Allows direct access/positioning")
    print("• Variable-length: Uses only needed space (6 bytes for 'Python')")
    print("  - More efficient for space")
    print("  - Requires sequential reading")
    
    # Show file size
    import os
    file_size = os.path.getsize(filename)
    print(f"\nTotal file size: {file_size} bytes ({fixed_length} + {len(test_string)})")

if __name__ == "__main__":
    main()
