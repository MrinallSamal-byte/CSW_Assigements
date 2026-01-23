import random

students = ["John", "Riya", "Meera", "Amit", "Rahul", "Zara", "Sneha", "Kunal"]
random.shuffle(students)

teams = ["Team A", "Team B", "Team C", "Team D"]
for i, team in enumerate(teams):
    print(f"{team}: {students[i*2]}, {students[i*2+1]}")
