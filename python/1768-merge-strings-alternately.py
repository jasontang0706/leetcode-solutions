# 1768. Merge Strings Alternately | Easy | 2025-12-15
# Time complexity: O((n+m)²) worst case
# Space complexity: O(n+m)
# Approach: Alternate characters from the two strings and append the remainder of the longer string.

class Solution:
    def mergeAlternately(self, word1, word2):
        len1 = len(word1)
        len2 = len(word2)
        pos = 0
        merged = ""
        if len1 > len2:
            while pos < len2:
                merged += word1[pos]
                merged += word2[pos]
                pos += 1
            while pos < len1:
                merged += word1[pos]
                pos += 1
        elif len2 > len1:
            while pos < len1:
                merged += word1[pos]
                merged += word2[pos]
                pos += 1
            while pos < len2:
                merged += word2[pos]
                pos += 1
        else:
            while pos < len(word1) and pos < len(word2):
                merged += word1[pos]
                merged += word2[pos]
                pos += 1
        return merged
