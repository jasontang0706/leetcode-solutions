# 1502. Can Make Arithmetic Progression From Sequence | Easy | 2025-11-16
# Time complexity: O(n log n)
# Space complexity: O(n)
# Approach: Sort the array and verify that adjacent differences match.

class Solution:
    def canMakeArithmeticProgression(self, arr):
        position1 = len(arr) - 1
        newArray = sorted(arr)
        difference = newArray[position1] - newArray[position1 - 1]
        while position1 != 0:
            if difference == newArray[position1] - newArray[position1 - 1]:
                position1 -= 1
            else:
                return False
        return True
