"""
Assignment 7 - Question 8
Create a Python program that simulates dice rolls and analyzes probabilities
"""

# Solution for Question 8

def main():
    """Main function for Question 8"""
    import random
    import statistics
    from collections import Counter
    
    # Simulate rolling two dice 1000 times
    num_rolls = 1000
    dice_sums = []
    
    print("Dice Roll Simulation (Rolling 2 dice)")
    print("=" * 50)
    
    for _ in range(num_rolls):
        die1 = random.randint(1, 6)
        die2 = random.randint(1, 6)
        dice_sums.append(die1 + die2)
    
    # Count occurrences of each sum
    sum_counts = Counter(dice_sums)
    
    print(f"\nResults from {num_rolls} rolls:")
    print("-" * 40)
    print("Sum | Count | Frequency | Bar Chart")
    print("-" * 40)
    
    for dice_sum in range(2, 13):
        count = sum_counts.get(dice_sum, 0)
        frequency = count / num_rolls
        bar = "█" * int(frequency * 100)
        print(f" {dice_sum:2d} | {count:4d} | {frequency:7.3f}  | {bar}")
    
    print("\n" + "=" * 50)
    print("\nStatistics:")
    print("-" * 40)
    print(f"Mean: {statistics.mean(dice_sums):.2f}")
    print(f"Median: {statistics.median(dice_sums):.2f}")
    print(f"Mode: {statistics.mode(dice_sums)}")
    print(f"Standard Deviation: {statistics.stdev(dice_sums):.2f}")
    
    # Most and least common sums
    most_common = sum_counts.most_common(1)[0]
    least_common = sum_counts.most_common()[-1]
    
    print(f"\nMost common sum: {most_common[0]} ({most_common[1]} times)")
    print(f"Least common sum: {least_common[0]} ({least_common[1]} times)")
    
    # Theoretical vs Actual
    print("\n" + "=" * 50)
    print("\nTheoretical vs Actual Probabilities:")
    print("-" * 40)
    theoretical_probs = {
        2: 1/36, 3: 2/36, 4: 3/36, 5: 4/36, 6: 5/36, 7: 6/36,
        8: 5/36, 9: 4/36, 10: 3/36, 11: 2/36, 12: 1/36
    }
    
    print("Sum | Theoretical | Actual  | Difference")
    print("-" * 40)
    for dice_sum in range(2, 13):
        theoretical = theoretical_probs[dice_sum]
        actual = sum_counts.get(dice_sum, 0) / num_rolls
        diff = abs(theoretical - actual)
        print(f" {dice_sum:2d} |   {theoretical:.4f}    | {actual:.4f} |  {diff:.4f}")
    
    return dice_sums

if __name__ == "__main__":
    main()
