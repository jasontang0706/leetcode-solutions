# 367. Valid Perfect Square | Easy | 2026-12-08
# Time complexity: O(√n)
# Space complexity: O(1)
# Approach: Subtract successive odd numbers until the remainder is zero or negative.

class Solution:
    def isPerfectSquare(self, num):
        step = 1
        while num > 0:
            num -= step
            step += 2
            if num == 0:
                return True
        return False
