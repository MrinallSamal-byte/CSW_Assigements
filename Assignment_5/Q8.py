string = "Python"

fixed_length = string.ljust(20)
with open("fixed.txt", "w") as f:
    f.write(fixed_length)

with open("variable.txt", "w") as f:
    f.write(string)

print(f"Fixed length storage: '{fixed_length}' (20 bytes)")
print(f"Variable length storage: '{string}' (6 bytes)")
