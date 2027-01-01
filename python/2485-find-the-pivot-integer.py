# 2485. Find the Pivot Integer | Easy | 2025-11-16
# Time complexity: O(n²)
# Space complexity: O(1)
# Approach: Try each pivot and compare the sums on both sides, including the pivot.

class Solution:
    def pivotInteger(self, n):
        for number in range(n + 1):
            if sum(range(1, number + 1)) == sum(range(number, n + 1)):
                return number
        return -1
