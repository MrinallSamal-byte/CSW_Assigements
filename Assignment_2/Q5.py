"""
Assignment 2 - Question 5
Write a Python function that takes a dictionary containing student names as keys L2,L3 andtheirlistofscores(integers)asvalues. Thefunctionshouldcalculatetheaver- agescoreforeachstudentandreturnthenameofthestudentwhohasthehighest averagescore. Input: A dictionary where each key is a student’s name and each value is a list of integer scores. (e.g., students scores = {”Ram”: [85, 90, 92], ”Laxman”: [70, 80, 88], ”Janaki”: [95, 100, 90]}) Output: Displaythenameofthestudentwiththehighestaveragescore.
"""

# Solution for Question 5

def find_top_student(students_scores):
    """
    Find the student with the highest average score.
    
    Args:
        students_scores: Dictionary with student names as keys and list of scores as values
    
    Returns:
        str: Name of student with highest average score
    """
    if not students_scores:
        return None
    
    top_student = None
    highest_avg = -1
    
    print("\n" + "="*60)
    print("STUDENT AVERAGES")
    print("="*60)
    
    for student, scores in students_scores.items():
        # Calculate average
        avg_score = sum(scores) / len(scores)
        print(f"{student:15s}: Scores={scores}, Average={avg_score:.2f}")
        
        # Track highest average
        if avg_score > highest_avg:
            highest_avg = avg_score
            top_student = student
    
    return top_student

def main():
    """Main function for Question 5"""
    print("Student Performance Analyzer")
    print("="*60)
    
    # Example dictionary of student scores
    students_scores = {
        "Ram": [85, 90, 92],
        "Laxman": [70, 80, 88],
        "Janaki": [95, 100, 90]
    }
    
    print("\nInput Data:")
    for student, scores in students_scores.items():
        print(f"  {student}: {scores}")
    
    # Find top student
    top_student = find_top_student(students_scores)
    
    # Display result
    print("\n" + "="*60)
    print("RESULT")
    print("="*60)
    if top_student:
        avg = sum(students_scores[top_student]) / len(students_scores[top_student])
        print(f"Student with highest average: {top_student}")
        print(f"Average score: {avg:.2f}")

if __name__ == "__main__":
    main()
