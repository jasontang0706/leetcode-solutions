# 3516. Find Closest Person | Easy | 2025-09-03
# Time complexity: O(1)
# Space complexity: O(1)
# Approach: Compare the absolute distances from the target to the two positions.

class Solution:
    def findClosest(self, x, y,  z):
        XDistance = abs(z - x)
        YDistance = abs(z - y)
        if XDistance > YDistance:
            return 2
        elif XDistance < YDistance:
            return 1
        elif XDistance == YDistance:
            return 0
