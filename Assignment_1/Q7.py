"""
Assignment 1 - Question 7
DevelopaPythonprogramthatreadsasentencefromtheuser, splitsitintowords, L2,L3 sortstheminreversealphabeticalorder,andjoinsthemusingacustomseparator providedbytheuser. Theprogramshouldignorepunctuationmarksduringprocessingsothatonlyvalid wordsareconsideredforsorting. Input: A sentence and a custom separator entered by the user (e.g., “Hello, world! Python.”,“—”). Output: Displaythesortedwordsjoinedbythespecifiedseparator. Forexample: world—python—hello
"""

# Solution for Question 7

def main():
    """Main function for Question 7"""
    import string
    
    # Get sentence from user
    sentence = input("Enter a sentence: ")
    
    # Get custom separator from user
    separator = input("Enter a custom separator: ")
    
    # Remove punctuation from sentence
    # Create translation table to remove punctuation
    translator = str.maketrans('', '', string.punctuation)
    cleaned_sentence = sentence.translate(translator)
    
    # Split into words
    words = cleaned_sentence.split()
    
    # Convert to lowercase for proper sorting
    words_lower = [word.lower() for word in words]
    
    # Sort in reverse alphabetical order
    words_lower.sort(reverse=True)
    
    # Join with custom separator
    result = separator.join(words_lower)
    
    # Display result
    print("\n" + "="*60)
    print("RESULT")
    print("="*60)
    print(f"Original sentence: {sentence}")
    print(f"Cleaned words    : {words_lower}")
    print(f"Sorted & Joined  : {result}")

if __name__ == "__main__":
    main()
