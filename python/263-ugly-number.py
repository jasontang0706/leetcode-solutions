# 263. Ugly Number | Easy | 2025-11-23
# Time complexity: O(log n)
# Space complexity: O(1)
# Approach: Divide out factors of two, three, and five and check whether one remains.

class Solution:
    def isUgly(self, n):
        if n <= 0:
            return False
        while n % 2 == 0:
            n = n / 2
        while n % 3 == 0:
            n = n / 3
        while n % 5 == 0:
            n = n / 5
        if n == 1:
            return True
        else:
            return False
