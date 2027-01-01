# 268. Missing Number | Easy | 2026-03-27
# Time complexity: O(n log n)
# Space complexity: O(n)
# Approach: Sort the numbers and look for a gap, then check the endpoints if no internal gap exists.

class Solution:
    def missingNumber(self, nums):
        nums = sorted(nums)
        for i in range(len(nums) - 1):
            if nums[i] + 1 == nums[i + 1]:
                continue
            else:
                return nums[i] + 1
        if len(nums) not in nums:
            return len(nums)
        else:
            return 0
