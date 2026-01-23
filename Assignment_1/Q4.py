def is_palindrome_forloop(s):
    s = s.lower()
    for i in range(len(s) // 2):
        if s[i] != s[len(s) - 1 - i]:
            return False
    return True

def is_palindrome_twopointer(s):
    s = ''.join(c.lower() for c in s if c.isalnum())
    left, right = 0, len(s) - 1
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True

text = input("Enter a string: ")
result1 = "Palindrome" if is_palindrome_forloop(text) else "Not Palindrome"
result2 = "Palindrome" if is_palindrome_twopointer(text) else "Not Palindrome"
print(f"For-loop Check: {result1}, Two-pointer Check: {result2}")
