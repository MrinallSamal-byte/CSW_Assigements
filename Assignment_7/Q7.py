"""
Assignment 7 - Question 7
Create a Python program that generates random data and performs statistical analysis
"""

# Solution for Question 7

def main():
    """Main function for Question 7"""
    import random
    import statistics
    
    # Generate random test scores (0-100) for 50 students
    test_scores = [random.randint(0, 100) for _ in range(50)]
    
    print("Statistical Analysis of Test Scores")
    print("=" * 50)
    
    print("\nTest scores (first 20):")
    print(test_scores[:20])
    
    print("\n" + "=" * 50)
    print("\nStatistical Measures:")
    print("-" * 40)
    print(f"Count: {len(test_scores)}")
    print(f"Mean: {statistics.mean(test_scores):.2f}")
    print(f"Median: {statistics.median(test_scores):.2f}")
    print(f"Mode: {statistics.mode(test_scores)}")
    print(f"Standard Deviation: {statistics.stdev(test_scores):.2f}")
    print(f"Variance: {statistics.variance(test_scores):.2f}")
    print(f"Minimum: {min(test_scores)}")
    print(f"Maximum: {max(test_scores)}")
    print(f"Range: {max(test_scores) - min(test_scores)}")
    
    # Grade distribution
    print("\n" + "=" * 50)
    print("\nGrade Distribution:")
    print("-" * 40)
    grade_a = sum(1 for score in test_scores if score >= 90)
    grade_b = sum(1 for score in test_scores if 80 <= score < 90)
    grade_c = sum(1 for score in test_scores if 70 <= score < 80)
    grade_d = sum(1 for score in test_scores if 60 <= score < 70)
    grade_f = sum(1 for score in test_scores if score < 60)
    
    print(f"A (90-100): {grade_a} students ({grade_a/len(test_scores)*100:.1f}%)")
    print(f"B (80-89): {grade_b} students ({grade_b/len(test_scores)*100:.1f}%)")
    print(f"C (70-79): {grade_c} students ({grade_c/len(test_scores)*100:.1f}%)")
    print(f"D (60-69): {grade_d} students ({grade_d/len(test_scores)*100:.1f}%)")
    print(f"F (0-59): {grade_f} students ({grade_f/len(test_scores)*100:.1f}%)")
    
    return test_scores

if __name__ == "__main__":
    main()
