# 80. Remove Duplicates from Sorted Array II | Medium | 2026-12-25
# Time complexity: O(n)
# Space complexity: O(1)
# Approach: Write each value into the next available slot when it would occur at most twice.

class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        k = 0
        for number in nums:
            if k < 2 or number != nums[k - 2]:
                nums[k] = number
                k += 1
        return k
