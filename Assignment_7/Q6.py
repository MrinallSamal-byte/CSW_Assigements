"""
Assignment 7 - Question 6
Write a Python function that simulates spinning a 6-segment wheel (segments numbered 1 to 6) 2,000 times. Use random.randint(1, 6) to generate results.
"""

# Solution for Question 6

def main():
    """Main function for Question 6"""
    import random
    from collections import Counter
    import statistics
    
    # Simulate spinning a 6-segment wheel 2,000 times
    spins = [random.randint(1, 6) for _ in range(2000)]
    
    # Count occurrences of each segment
    segment_counts = Counter(spins)
    
    print("Wheel Spin Simulation Results (2,000 spins)")
    print("=" * 50)
    print("\nSegment counts:")
    print("-" * 40)
    for segment in sorted(segment_counts.keys()):
        count = segment_counts[segment]
        percentage = (count / 2000) * 100
        print(f"Segment {segment}: {count} times ({percentage:.2f}%)")
    
    print("\n" + "=" * 50)
    print("\nStatistics:")
    print("-" * 40)
    print(f"Total spins: {len(spins)}")
    print(f"Mean: {statistics.mean(spins):.2f}")
    print(f"Median: {statistics.median(spins):.2f}")
    print(f"Mode: {statistics.mode(spins)}")
    print(f"Standard deviation: {statistics.stdev(spins):.2f}")
    
    # Find segment with highest and lowest appearance
    max_segment = max(segment_counts, key=segment_counts.get)
    min_segment = min(segment_counts, key=segment_counts.get)
    
    print(f"\nHighest appearance: Segment {max_segment} ({segment_counts[max_segment]} times)")
    print(f"Lowest appearance: Segment {min_segment} ({segment_counts[min_segment]} times)")
    
    return segment_counts

if __name__ == "__main__":
    main()
