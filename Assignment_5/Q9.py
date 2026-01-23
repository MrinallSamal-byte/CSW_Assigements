"""
Assignment 5 - Question 9
Write a program to demonstrate the difference between Big Endian and Little L2, L3 Endian byte ordering using the struct module. Store the same integer in both formats and display the raw byte sequences. Input: 1025 Output: Little Endian: b'\x01\x04' Big Endian: b'\x04\x01'.
"""

# Solution for Question 9

import struct

def main():
    """Main function for Question 9"""
    print("Big Endian vs Little Endian Byte Ordering")
    print("="*60)
    
    number = 1025
    
    print(f"Input integer: {number}")
    print(f"Binary representation: {bin(number)} = 0b10000000001")
    print(f"Hexadecimal: {hex(number)} = 0x401")
    
    # Pack as Little Endian (format '<H' where < means little-endian, H means unsigned short)
    little_endian = struct.pack('<H', number)
    
    # Pack as Big Endian (format '>H' where > means big-endian)
    big_endian = struct.pack('>H', number)
    
    print("\n" + "="*60)
    print("Byte Sequences:")
    print("="*60)
    
    print(f"\nLittle Endian: {little_endian}")
    print(f"  Hex bytes: {little_endian.hex()}")
    print(f"  Individual bytes: {[hex(b) for b in little_endian]}")
    
    print(f"\nBig Endian: {big_endian}")
    print(f"  Hex bytes: {big_endian.hex()}")
    print(f"  Individual bytes: {[hex(b) for b in big_endian]}")
    
    print("\n" + "="*60)
    print("Explanation:")
    print("="*60)
    print(f"Number 1025 = 0x0401")
    print("\n• Little Endian: Least significant byte first")
    print(f"  Stores as: 0x01 0x04")
    print("  (lower byte 0x01 comes first)")
    
    print("\n• Big Endian: Most significant byte first")
    print(f"  Stores as: 0x04 0x01")
    print("  (higher byte 0x04 comes first)")
    
    # Verify by unpacking
    little_unpacked = struct.unpack('<H', little_endian)[0]
    big_unpacked = struct.unpack('>H', big_endian)[0]
    
    print("\n" + "="*60)
    print("Verification (unpacking):")
    print("="*60)
    print(f"Little Endian unpacked: {little_unpacked}")
    print(f"Big Endian unpacked: {big_unpacked}")
    print(f"Both correctly represent: {number}")

if __name__ == "__main__":
    main()
