class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = ''.join([letter for letter in s if letter.isalnum()]).lower()
        return s == s[::-1]
