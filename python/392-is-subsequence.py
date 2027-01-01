# 392. Is Subsequence | Easy | 2026-01-28
# Time complexity: O(n)
# Space complexity: O(1)
# Approach: Advance through the longer string and consume characters of the shorter string whenever they match.

class Solution:
    def isSubsequence(self, s, t):
        pt = 0
        ps = 0
        if not s:
            return True
        if not t and not s:
            return True
        if not t and s != '':
            return False
        while pt < len(t):
            if t[pt] == s[ps]:
                pt += 1
                ps += 1
            else:
                pt += 1
            if ps == len(s):
                return True
        return False
