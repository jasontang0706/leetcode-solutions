# 448. Find All Numbers Disappeared in an Array | Easy | 2025-11-11
# Time complexity: O(n)
# Space complexity: O(n)
# Approach: Subtract the input set from the set of integers from one through the array length.

class Solution:
    def findDisappearedNumbers(self, nums):
        return list(set(range(1, len(nums) + 1)) - set(nums))
