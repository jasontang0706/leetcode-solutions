# 242. Valid Anagram | Easy | 2025-10-06
# Time complexity: O(n²)
# Space complexity: O(n)
# Approach: Remove each character of the second string from a list of the first string’s characters.

class Solution:
    def isAnagram(self, s, t):
        i = []
        k = 0
        for x in s:
            i.append(x)
        if len(s) != len(t):
            return False
        for x in t:
            if x in i:
                k += 1
                i.remove(x)
            else:
                return False
        if k == len(s):
            return True
