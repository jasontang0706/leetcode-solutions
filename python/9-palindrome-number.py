# 9. Palindrome Number | Easy | 2025-11-16
# Time complexity: O(d)
# Space complexity: O(d)
# Approach: Convert the integer to a string and compare it with its reversal.

class Solution:
    def isPalindrome(self, x):
        x = str(x)
        reverseX = x[::-1]
        if x == reverseX:
            return True
        else:
            return False
