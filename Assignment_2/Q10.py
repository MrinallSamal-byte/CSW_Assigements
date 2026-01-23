students = [
    {"info": (1, "Alice"), "marks": [85, 90, 88], "skills": {"Python", "Java"}},
    {"info": (2, "Bob"), "marks": [78, 82, 80], "skills": {"C", "Python"}},
    {"info": (3, "Charlie"), "marks": [92, 95, 90], "skills": {"Java", "C++"}}
]

for student in students:
    avg = sum(student["marks"]) / len(student["marks"])
    print(f"{student['info'][1]} - Average: {avg}")

all_skills = {}
for student in students:
    for skill in student["skills"]:
        all_skills[skill] = all_skills.get(skill, 0) + 1
print(f"Skill frequency: {all_skills}")

top_student = max(students, key=lambda s: sum(s["marks"]) / len(s["marks"]))
print(f"Top student: {top_student['info'][1]}")
