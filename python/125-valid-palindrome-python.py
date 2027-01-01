# 125. Valid Palindrome | Easy | 2025-09-30
# Time complexity: O(n²) worst case
# Space complexity: O(n)
# Approach: Filter alphanumeric characters, reverse the filtered string, and compare them without case.

class Solution:
    def isPalindrome(self, s):
        fixedString = ''
        for letter in s:
            if letter.isalpha() or letter.isdigit():
                fixedString += letter
        reversedString = ''
        for letter in reversed(fixedString):
            if letter.isalpha() or letter.isdigit():
                reversedString += letter
        if fixedString.lower() == reversedString.lower():
            return True
        else:
            return False
