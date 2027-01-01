# 70. Climbing Stairs | Easy | 2026-10-07
# Time complexity: O(n)
# Space complexity: O(1)
# Approach: Iteratively update two Fibonacci-like counts for the number of ways to climb the stairs.

class Solution:
    def climbStairs(self, n):
        one, two = 1, 1
        for i in range(n - 1):
            temp = one
            one = one + two
            two = temp
        return one
