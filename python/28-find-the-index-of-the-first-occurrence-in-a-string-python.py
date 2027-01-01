# 28. Find the Index of the First Occurrence in a String | Easy | 2025-09-24
# Time complexity: O(nm)
# Space complexity: O(m)
# Approach: Compare each candidate substring with the needle until a match is found.

class Solution:
    def strStr(self, haystack, needle):
        pos = 0
        length = len(needle)
        for letter in range(len(haystack)):
            if haystack[pos:pos + length] == needle:
                return pos
            else:
                pos += 1
            if pos + length == len(haystack) + 1:
                return -1
            continue
        return -1
