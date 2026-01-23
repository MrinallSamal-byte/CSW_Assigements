num = int(input("Enter a decimal number: "))

binary = bin(num)[2:]
octal = oct(num)[2:]
hexadecimal = hex(num)[2:]

print(f"Binary: {binary}, Digits: {len(binary)}")
print(f"Octal: {octal}, Digits: {len(octal)}")
print(f"Hexadecimal: {hexadecimal}, Digits: {len(hexadecimal)}")

print(f"Binary to Decimal: {int(binary, 2)}")
print(f"Octal to Decimal: {int(octal, 8)}")
print(f"Hexadecimal to Decimal: {int(hexadecimal, 16)}")
