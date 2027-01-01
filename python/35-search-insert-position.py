# 35. Search Insert Position | Easy | 2025-11-01
# Time complexity: O(n)
# Space complexity: O(1)
# Approach: Look for the target, then scan for the first value at least as large if it is absent.

class Solution:
    def searchInsert(self, nums, target):
        if target in nums:
            return nums.index(target)
        else:
            for number in nums:
                if target <= number:
                    return nums.index(number)
            return len(nums)
