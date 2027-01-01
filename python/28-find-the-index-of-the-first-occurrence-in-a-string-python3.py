# 28. Find the Index of the First Occurrence in a String | Easy | 2026-12-31
# Time complexity: O(nm)
# Space complexity: O(1)
# Approach: Compare characters sequentially and restart at the next candidate position after a mismatch.

class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        if haystack == needle:
            return 0
        elif len(haystack) < len(needle):
            return -1
        h = 0
        n = 0
        while h < len(haystack):
            if n == len(needle):
                return h - len(needle)
            elif haystack[h] == needle[n]:
                h += 1
                n += 1
            else:
                h = h - n + 1
                n = 0
        if n == len(needle):
            return h - len(needle)
        return -1
