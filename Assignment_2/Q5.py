students_scores = {"Ram": [85, 90, 92], "Laxman": [70, 80, 88], "Janaki": [95, 100, 90]}

averages = {name: sum(scores) / len(scores) for name, scores in students_scores.items()}
top_student = max(averages, key=averages.get)
print(f"Top student: {top_student} with average {averages[top_student]}")
