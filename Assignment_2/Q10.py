"""
Assignment 2 - Question 10
ThestudentinformationisstoredusingacombinationofdifferentPythondatastruc- L2,L3 tures: • List–containsmarksofstudentsindifferentsubjects. • Tuple–storesastudent’sinformationsuchas(ID,Name). • Set – keeps track of unique skills a student has (e.g., ”Python”, ”Java”, ”C”, ”C#”,”C++”). • Dictionary–representsafullstudentprofilewithkeyslike”info”,”marks”, and”skills”. Youaregivenalistofsuchstudentprofiles(eachrepresentedasadictionary).Write aPythonfunctionthatprocessesthisdataandperformsthefollowingtasks: • Calculateanddisplaytheaveragemarksofeachstudent. • Count the total occurrences of each skill across all students (e.g., how many studentsknowPython,Java,etc.). • Identifyanddisplaythetop-performingstudentbasedonaveragemarks. Input:Alistofstudentprofilesrepresentedasdictionaries,eachcontaining”info”, ”marks”,and”skills”. Output: Displaytheaveragemarksofeachstudent,theoverallskillfrequency,and thenameofthetop-performingstudent. 4
"""

# Solution for Question 10

def calculate_average_marks(marks):
    """Calculate average of marks list."""
    return sum(marks) / len(marks) if marks else 0

def process_student_data(students):
    """
    Process student data and perform various analyses.
    
    Args:
        students: List of student profile dictionaries
    
    Returns:
        tuple: (averages, skill_frequency, top_student)
    """
    averages = {}
    skill_frequency = {}
    
    # Process each student
    for student in students:
        student_id, name = student['info']
        marks = student['marks']
        skills = student['skills']
        
        # Calculate average marks
        avg = calculate_average_marks(marks)
        averages[name] = avg
        
        # Count skill occurrences
        for skill in skills:
            skill_frequency[skill] = skill_frequency.get(skill, 0) + 1
    
    # Find top performer
    top_student = max(averages.items(), key=lambda x: x[1])
    
    return averages, skill_frequency, top_student

def main():
    """Main function for Question 10"""
    print("Student Information Management System")
    print("="*70)
    
    # Sample student data
    students = [
        {
            'info': (101, 'Alice'),
            'marks': [85, 90, 88, 92],
            'skills': {'Python', 'Java', 'C++'}
        },
        {
            'info': (102, 'Bob'),
            'marks': [78, 82, 85, 80],
            'skills': {'Python', 'C', 'Java'}
        },
        {
            'info': (103, 'Charlie'),
            'marks': [92, 95, 90, 88],
            'skills': {'Python', 'C++', 'C#'}
        },
        {
            'info': (104, 'Diana'),
            'marks': [88, 85, 90, 87],
            'skills': {'Java', 'C++', 'Python'}
        }
    ]
    
    print("\nStudent Profiles:")
    for student in students:
        student_id, name = student['info']
        print(f"\n  ID: {student_id}, Name: {name}")
        print(f"    Marks: {student['marks']}")
        print(f"    Skills: {student['skills']}")
    
    # Process student data
    averages, skill_frequency, top_student = process_student_data(students)
    
    # Display average marks
    print("\n" + "="*70)
    print("1. AVERAGE MARKS OF EACH STUDENT")
    print("="*70)
    for name, avg in averages.items():
        print(f"  {name:15s}: {avg:.2f}")
    
    # Display skill frequency
    print("\n" + "="*70)
    print("2. SKILL FREQUENCY ACROSS ALL STUDENTS")
    print("="*70)
    # Sort by frequency (descending)
    sorted_skills = sorted(skill_frequency.items(), key=lambda x: x[1], reverse=True)
    for skill, count in sorted_skills:
        print(f"  {skill:15s}: {count} student(s)")
    
    # Display top performer
    print("\n" + "="*70)
    print("3. TOP PERFORMING STUDENT")
    print("="*70)
    print(f"  Name: {top_student[0]}")
    print(f"  Average Marks: {top_student[1]:.2f}")

if __name__ == "__main__":
    main()
