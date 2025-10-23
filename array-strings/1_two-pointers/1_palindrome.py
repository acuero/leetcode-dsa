
def is_palindrome(s: str) -> bool:
    """
    Example 1: Given a string s, return true if it is a palindrome, false otherwise.

    A string is a palindrome if it reads the same forward as backward. 
    That means, after reversing it, it is still the same string. 
    For example: "abcdcba", or "racecar".
    """
    left = 0
    right = len(s) - 1

    while left < right:
        if s[left] == s[right]:
            left += 1
            right -= 1
        else:
            return False
    return True

print(is_palindrome("racecar")) # True
print(is_palindrome("aceba")) # False
print(is_palindrome("abcdcba")) # True