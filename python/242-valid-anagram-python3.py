# 242. Valid Anagram | Easy | 2026-12-30
# Time complexity: O(n log n)
# Space complexity: O(n)
# Approach: Sort both strings and compare the resulting character sequences.

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) == 0:
            return len(t) == 0
        elif len(t) == 0:
            return len(s) == 0
        elif s == t:
            return True
        elif len(s) != len(t):
            return False
        return ''.join(sorted(s)) == ''.join(sorted(t))
