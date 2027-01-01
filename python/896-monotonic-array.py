# 896. Monotonic Array | Easy | 2026-10-08
# Time complexity: O(n)
# Space complexity: O(n)
# Approach: Record increases and decreases, returning false if both occur.

class Solution:
    def isMonotonic(self, nums):
        if len(nums) == 1:
            return True
        check = []
        for i in range(len(nums) - 1):
            if nums[i] < nums[i + 1]:
                check.append("increasing")
            elif nums[i] > nums[i + 1]:
                check.append("decreasing")
            else:
                continue
            if "increasing" in check and "decreasing" in check:
                return False
        else:
            return True
