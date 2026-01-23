"""
Assignment 7 - Question 5
L2, L3 You are given a list of 8 student names. Write a Python program that uses random.shuffle() to randomly rearrange the students and assign them into 4 project teams (Team A, B, C, D), each containing 2 students. Print the team assignments. Example Output: Team A: John, Riya Team B: Meera, Amit Team C: Rahul, Zara Team D: Sneha, Kunal
"""

# Solution for Question 5

def main():
    """Main function for Question 5"""
    import random
    
    # List of 8 student names
    students = ["John", "Riya", "Meera", "Amit", "Rahul", "Zara", "Sneha", "Kunal"]
    
    print("Original student list:")
    print(", ".join(students))
    print()
    
    # Shuffle the students randomly
    random.shuffle(students)
    
    # Assign students to teams (2 students per team)
    teams = ["Team A", "Team B", "Team C", "Team D"]
    
    print("Team assignments:")
    print("-" * 40)
    for i, team_name in enumerate(teams):
        student1 = students[i * 2]
        student2 = students[i * 2 + 1]
        print(f"{team_name}: {student1}, {student2}")
    
    return teams

if __name__ == "__main__":
    main()
