"""
Assignment 2 - Question 9
Write a Python program that checks voting eligibility using filter() and dictio- L2,L3 narycomprehension. Theprogramshouldperformthefollowingtasks: a) Usefilter()toextracteligiblevoters(age≥18andnationality=”Indian”). b) Countanddisplaythetotalnumberofeligiblevoters. c) Build a dictionary using dictionary comprehension in the format {’Eligible’:[...], ’Not Eligible’:[...]}. Input: A list of tuples containing voter information — name, age, and nationality. (e.g., [(”Amit”,22,”Indian”), (”John”,30,”USA”), (”Neha”,17,”Indian”), (”Ravi”,19,”Indian”)]) Output: Eligible: [”Amit”,”Ravi”] Count: 2 {’Eligible’: [’Amit’,’Ravi’],’NotEligible’: [’John’,’Neha’]} 3Qno. Questions Learning Levels
"""

# Solution for Question 9

def main():
    """Main function for Question 9"""
    print("Voting Eligibility Checker")
    print("="*70)
    
    # Input: List of tuples with voter information
    voters = [
        ("Amit", 22, "Indian"),
        ("John", 30, "USA"),
        ("Neha", 17, "Indian"),
        ("Ravi", 19, "Indian"),
        ("Sara", 25, "Indian"),
        ("Mike", 16, "Indian")
    ]
    
    print("\nVoter Information:")
    for name, age, nationality in voters:
        print(f"  {name}: Age={age}, Nationality={nationality}")
    
    # a) Use filter() to extract eligible voters (age >= 18 and nationality = "Indian")
    eligible_voters = list(filter(
        lambda voter: voter[1] >= 18 and voter[2] == "Indian",
        voters
    ))
    
    # Extract names of eligible voters
    eligible_names = [voter[0] for voter in eligible_voters]
    
    print("\n" + "="*70)
    print("a) Eligible Voters (using filter())")
    print("="*70)
    print(f"Eligible: {eligible_names}")
    
    # b) Count and display total number of eligible voters
    count = len(eligible_voters)
    
    print("\n" + "="*70)
    print("b) Count of Eligible Voters")
    print("="*70)
    print(f"Count: {count}")
    
    # c) Build dictionary using dictionary comprehension
    # Format: {'Eligible': [...], 'Not Eligible': [...]}
    voter_dict = {
        'Eligible': [voter[0] for voter in voters if voter[1] >= 18 and voter[2] == "Indian"],
        'Not Eligible': [voter[0] for voter in voters if voter[1] < 18 or voter[2] != "Indian"]
    }
    
    print("\n" + "="*70)
    print("c) Categorized Voters Dictionary (using dict comprehension)")
    print("="*70)
    print(voter_dict)
    
    print("\nDetailed breakdown:")
    print(f"  Eligible voters: {', '.join(voter_dict['Eligible'])}")
    print(f"  Not eligible voters: {', '.join(voter_dict['Not Eligible'])}")

if __name__ == "__main__":
    main()
