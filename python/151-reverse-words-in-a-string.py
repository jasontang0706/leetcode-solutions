# 151. Reverse Words in a String | Medium | 2026-01-27
# Time complexity: O(n)
# Space complexity: O(n)
# Approach: Split on whitespace, reverse the word list, and join it with single spaces.

class Solution:
    def reverseWords(self, s):
        return ' '.join(s.split()[::-1])
