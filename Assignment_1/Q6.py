"""
Assignment 1 - Question 6
DesignandimplementaPythonprogramthatperformsbothencryptionanddecryp- L2,L3 tionofastring. The encryption function should first reverse the input string and then swap every adjacentpairofcharacterstogeneratetheencryptedtext. Thedecryptionfunction shouldreversethisprocesstoobtaintheoriginalstring. Input: Astringenteredbytheuser(e.g.,“hello”) Output: Displayboththeencryptedanddecryptedstrings. Forexample: Encrypted: eholl, Decrypted: hello 2Qno. Questions Learning Levels
"""

# Solution for Question 6

def encrypt_string(s):
    """
    Encrypt a string by reversing it and swapping adjacent pairs.
    
    Args:
        s: Input string
    
    Returns:
        str: Encrypted string
    """
    # Step 1: Reverse the string
    reversed_s = s[::-1]
    
    # Step 2: Swap adjacent pairs
    encrypted = list(reversed_s)
    for i in range(0, len(encrypted) - 1, 2):
        # Swap adjacent characters
        encrypted[i], encrypted[i + 1] = encrypted[i + 1], encrypted[i]
    
    return ''.join(encrypted)

def decrypt_string(s):
    """
    Decrypt a string by reversing the encryption process.
    
    Args:
        s: Encrypted string
    
    Returns:
        str: Decrypted (original) string
    """
    # Step 1: Swap adjacent pairs back (same operation)
    decrypted = list(s)
    for i in range(0, len(decrypted) - 1, 2):
        # Swap adjacent characters
        decrypted[i], decrypted[i + 1] = decrypted[i + 1], decrypted[i]
    
    # Step 2: Reverse the string back
    original = ''.join(decrypted)[::-1]
    
    return original

def main():
    """Main function for Question 6"""
    # Get input from user
    text = input("Enter a string to encrypt: ")
    
    # Encrypt the string
    encrypted = encrypt_string(text)
    
    # Decrypt the string
    decrypted = decrypt_string(encrypted)
    
    # Display results
    print("\n" + "="*60)
    print("ENCRYPTION/DECRYPTION RESULTS")
    print("="*60)
    print(f"Original   : {text}")
    print(f"Encrypted  : {encrypted}")
    print(f"Decrypted  : {decrypted}")
    
    # Verify correctness
    if text == decrypted:
        print("\n✓ Encryption/Decryption verified successfully!")
    else:
        print("\n✗ Verification failed!")
    
    # Additional test cases
    print("\n" + "="*60)
    print("Additional test cases:")
    test_cases = ["hello", "python", "abcdef", "test"]
    
    for test in test_cases:
        enc = encrypt_string(test)
        dec = decrypt_string(enc)
        print(f"\nOriginal: {test} → Encrypted: {enc} → Decrypted: {dec}")

if __name__ == "__main__":
    main()
