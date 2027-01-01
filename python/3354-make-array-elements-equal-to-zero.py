# 3354. Make Array Elements Equal to Zero | Easy | 2025-10-28
# Time complexity: O(n²)
# Space complexity: O(n)
# Approach: Simulate both directions from every zero and count runs that reduce the entire array to zero.

class Solution:
    def countValidSelections(self, nums):
        solutions = 0
        listIndex = [i for i, num in enumerate(nums) if num == 0]
        for i in listIndex:
            for direction in ['left', 'right']:
                position = i
                copy = nums[:]
                lf = direction == 'left'
                while 0 <= position < len(copy):
                    if copy[position] != 0:
                        copy[position] -= 1
                        lf = not lf
                    if lf == True:
                        position -= 1
                    else:
                        position += 1
                if all(x == 0 for x in copy):
                    solutions += 1
        return solutions
