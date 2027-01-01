# 27. Remove Element | Easy | 2025-09-30
# Time complexity: O(n²)
# Space complexity: O(1)
# Approach: Remove matching values while iterating forward and backward, then return the remaining length.

class Solution:
    def removeElement(self, nums, val):
        for number in nums:
            if number == val:
                nums.remove(number)
        for number in reversed(nums):
            if number == val:
                nums.remove(number)
        return len(nums)
