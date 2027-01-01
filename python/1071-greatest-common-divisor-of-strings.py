# 1071. Greatest Common Divisor of Strings | Easy | 2026-02-07
# Time complexity: O(n² + nm)
# Space complexity: O(n+m)
# Approach: Try every prefix of the first string and retain the longest one that repeats to form both strings.

class Solution:
    def gcdOfStrings(self, str1, str2):
        biggestPrefix = ''
        for i in range(1, len(str1) + 1):
            prefix = str1[:i:]
            if prefix * (len(str2) // len(prefix)) == str2 and prefix * (len(str1) // len(prefix)) == str1:
                biggestPrefix = prefix
        return biggestPrefix
