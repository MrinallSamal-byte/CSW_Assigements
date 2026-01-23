"""
Assignment 1 - Question 9
Develop a Python program that processes a paragraph of text entered by the user. L2,L3 Theprogramshouldperformthefollowingtasks: • Convert the entire paragraph into title case (each word starts with a capital letter). • Removeextraspacesbetweenwordsusingthesplit()andjoin()methods. • Countanddisplaytheoccurrencesofeachvowel(A,E,I,O,U)usingtheirchar- actercodes. Input: Aparagraphenteredbytheuser(e.g.,“thisisanexampleparagraph”). Output:Displaythecleanedandtitle-casedparagraph,followedbythecountofeach vowel. Forexample: Processed Text: This Is An Example Paragraph Vowel Counts (cid:25) A: 3, E: 2, I: 1, O: 0, U: 0
"""

# Solution for Question 9

def main():
    """Main function for Question 9"""
    # Get paragraph from user
    paragraph = input("Enter a paragraph: ")
    
    # Remove extra spaces using split() and join()
    cleaned_paragraph = ' '.join(paragraph.split())
    
    # Convert to title case
    title_cased = cleaned_paragraph.title()
    
    # Count vowels using character codes
    vowels = {'A': 0, 'E': 0, 'I': 0, 'O': 0, 'U': 0}
    
    # Convert to uppercase for counting
    text_upper = title_cased.upper()
    
    for char in text_upper:
        # Check using character code
        char_code = ord(char)
        # A=65, E=69, I=73, O=79, U=85
        if char_code == 65:  # A
            vowels['A'] += 1
        elif char_code == 69:  # E
            vowels['E'] += 1
        elif char_code == 73:  # I
            vowels['I'] += 1
        elif char_code == 79:  # O
            vowels['O'] += 1
        elif char_code == 85:  # U
            vowels['U'] += 1
    
    # Display results
    print("\n" + "="*60)
    print("PROCESSED TEXT")
    print("="*60)
    print(title_cased)
    
    print("\n" + "="*60)
    print("VOWEL COUNTS")
    print("="*60)
    vowel_count_str = ", ".join([f"{vowel}: {count}" for vowel, count in vowels.items()])
    print(vowel_count_str)

if __name__ == "__main__":
    main()
