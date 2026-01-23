class Student:
    def __init__(self, name, roll):
        self.name = name
        self.roll = roll

n = int(input("Enter number of students: "))
students = []

for i in range(n):
    name = input(f"Enter name of student {i+1}: ")
    roll = input(f"Enter roll number of student {i+1}: ")
    students.append(Student(name, roll))

print("\nStudent Details:")
for student in students:
    print(f"Name: {student.name}, Roll: {student.roll}")
