# 1. Two Sum | Easy | 2026-09-04
# Time complexity: O(n²)
# Space complexity: O(1)
# Approach: Scan later positions for a matching sum, using the first index of each value.

class Solution:
    def twoSum(self, nums, target):
        for number in nums:
            i = nums.index(number) + 1
            while i < len(nums):
                if number + nums[i] == target:
                    return nums.index(number), i
                i += 1
