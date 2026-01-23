"""
Assignment 1 - Question 5
DesignandimplementaPythonprogramthatreadsadecimalnumberfromtheuser L1,L2 andperformsmultiplebaseconversions. Theprogramshould: • Convert the decimal number into its Binary, Octal, and Hexadecimal repre- sentationsusingthebuilt-infunctions. • Displayallthreeconvertedvalueswithouttheirprefixes(0b,0o,0x). • Countanddisplaythenumberofdigitsineachconvertedrepresentation. • Reverse the conversion — convert the binary, octal, and hexadecimal strings backtodecimalusingtheint(string, base)function—anddisplaythere- sultstoverifycorrectness. Input: Adecimalnumberenteredbytheuser(e.g.,255). Output: Display the binary, octal, and hexadecimal forms (without prefixes) and theirdigitcounts.Thenshowthedecimalvaluesobtainedbyreconvertingeachrep- resentation.
"""

# Solution for Question 5

def main():
    """Main function for Question 5"""
    # Get decimal number from user
    try:
        decimal_num = int(input("Enter a decimal number: "))
    except ValueError:
        print("Error: Invalid number entered.")
        return
    
    # Convert to different bases (without prefixes)
    binary = bin(decimal_num)[2:]  # Remove '0b' prefix
    octal = oct(decimal_num)[2:]   # Remove '0o' prefix
    hexadecimal = hex(decimal_num)[2:]  # Remove '0x' prefix
    
    # Display conversions
    print("\n" + "="*60)
    print("BASE CONVERSIONS")
    print("="*60)
    print(f"Decimal       : {decimal_num}")
    print(f"Binary        : {binary}")
    print(f"Octal         : {octal}")
    print(f"Hexadecimal   : {hexadecimal}")
    
    # Count and display number of digits
    print("\n" + "="*60)
    print("DIGIT COUNTS")
    print("="*60)
    print(f"Binary digits        : {len(binary)}")
    print(f"Octal digits         : {len(octal)}")
    print(f"Hexadecimal digits   : {len(hexadecimal)}")
    
    # Reverse conversion (verify correctness)
    binary_to_decimal = int(binary, 2)
    octal_to_decimal = int(octal, 8)
    hex_to_decimal = int(hexadecimal, 16)
    
    print("\n" + "="*60)
    print("REVERSE CONVERSIONS (Verification)")
    print("="*60)
    print(f"Binary '{binary}' to Decimal      : {binary_to_decimal}")
    print(f"Octal '{octal}' to Decimal        : {octal_to_decimal}")
    print(f"Hexadecimal '{hexadecimal}' to Decimal : {hex_to_decimal}")
    
    # Verify all conversions are correct
    if binary_to_decimal == octal_to_decimal == hex_to_decimal == decimal_num:
        print("\n✓ All conversions verified successfully!")
    else:
        print("\n✗ Conversion verification failed!")

if __name__ == "__main__":
    main()
