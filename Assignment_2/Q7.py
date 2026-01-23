"""
Assignment 2 - Question 7
Write a Python program that demonstrates the use of set comprehension, dictio- L1,L2 narycomprehension,andlambdafunctionwithsorting.Theprogramshouldper- formthefollowingtasks: a) Acceptalistofintegerswithduplicatevalues. b) Removeduplicatesusingsetcomprehension. c) Constructafrequencydictionaryusingdictionarycomprehension. d) Sortthenumbersindescendingorderoffrequencyusingthesorted()func- tionwithalambdaexpression. Input:Alistofintegerswithduplicates(e.g.,[4, 2, 7, 4, 2, 4, 9, 7, 9, 9]). Output:Displaytheuniquenumbers,frequencydictionary,andnumberssortedlist bydescendingfrequency.
"""

# Solution for Question 7

def main():
    """Main function for Question 7"""
    print("Set Comprehension, Dictionary Comprehension, and Lambda Functions")
    print("="*70)
    
    # Accept list of integers with duplicates
    numbers = [4, 2, 7, 4, 2, 4, 9, 7, 9, 9]
    
    print(f"\nInput list: {numbers}")
    
    # a) Remove duplicates using set comprehension
    unique_numbers = {num for num in numbers}
    
    print("\n" + "="*70)
    print("a) Remove Duplicates (Set Comprehension)")
    print("="*70)
    print(f"Unique numbers: {unique_numbers}")
    
    # b) Construct frequency dictionary using dictionary comprehension
    frequency_dict = {num: numbers.count(num) for num in unique_numbers}
    
    print("\n" + "="*70)
    print("b) Frequency Dictionary (Dictionary Comprehension)")
    print("="*70)
    print(f"Frequency: {frequency_dict}")
    for num, freq in frequency_dict.items():
        print(f"  {num}: appears {freq} time(s)")
    
    # c) Sort by descending frequency using sorted() with lambda
    sorted_by_freq = sorted(frequency_dict.items(), key=lambda x: x[1], reverse=True)
    
    print("\n" + "="*70)
    print("c) Sorted by Frequency (Lambda with sorted())")
    print("="*70)
    print("Numbers sorted by descending frequency:")
    for num, freq in sorted_by_freq:
        print(f"  {num}: {freq} occurrence(s)")
    
    # Display sorted numbers as list
    sorted_numbers = [num for num, freq in sorted_by_freq]
    print(f"\nSorted numbers list: {sorted_numbers}")

if __name__ == "__main__":
    main()
