"""
Assignment 1 - Question 10
Develop a Python program that counts the frequency of each word in a given sen- L2,L3 tencewhileignoringcaseandpunctuation. The program should process the sentence, remove punctuation marks, convert all words to lowercase, and then count how many times each unique word appears. Finally, displaythewordfrequenciesinaformattedstringsortedalphabeticallyby word. Input: Asentenceenteredbytheuser(e.g.,“Helloworld,hello!”). Output: Displaythesortedwordfrequenciesintheformat“word: count“. Forexample: hello: 2 world: 1 3
"""

# Solution for Question 10

def main():
    """Main function for Question 10"""
    import string
    
    # Get sentence from user
    sentence = input("Enter a sentence: ")
    
    # Remove punctuation
    translator = str.maketrans('', '', string.punctuation)
    cleaned_sentence = sentence.translate(translator)
    
    # Convert to lowercase
    cleaned_sentence = cleaned_sentence.lower()
    
    # Split into words
    words = cleaned_sentence.split()
    
    # Count word frequencies
    word_freq = {}
    for word in words:
        if word:  # Ignore empty strings
            word_freq[word] = word_freq.get(word, 0) + 1
    
    # Sort alphabetically by word
    sorted_words = sorted(word_freq.items())
    
    # Display results
    print("\n" + "="*60)
    print("WORD FREQUENCY COUNT")
    print("="*60)
    for word, count in sorted_words:
        print(f"{word}: {count}")

if __name__ == "__main__":
    main()
