students = ["Alice", "Bob", "Charlie", "David", "Eva"]

with open("students.txt", "w") as f:
    for student in students:
        f.write(student + "\n")

print("File 'students.txt' created successfully.")
print("Contents of the file:")

with open("students.txt", "r") as f:
    print(f.read())
