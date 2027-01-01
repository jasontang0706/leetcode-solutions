# 125. Valid Palindrome | Easy | 2026-12-26
# Time complexity: O(n)
# Space complexity: O(1)
# Approach: Compare alphanumeric characters from both ends, ignoring case and punctuation.

class Solution:
    def isPalindrome(self, s: str) -> bool:
        i = 0
        j = len(s) - 1
        while i < len(s):
            if not s[i].isalnum():
                i += 1
            elif not s[j].isalnum():
                j -= 1
            elif i == j:
                return True
            elif s[i].lower() == s[j].lower():
                i += 1
                j -= 1
            else:
                return False
        return True
