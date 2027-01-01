# 58. Length of Last Word | Easy | 2026-12-26
# Time complexity: O(n)
# Space complexity: O(n)
# Approach: Split the string on whitespace and measure its final word.

class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        return len(s.split()[-1])
