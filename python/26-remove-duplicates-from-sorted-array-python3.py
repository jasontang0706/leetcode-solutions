# 26. Remove Duplicates from Sorted Array | Easy | 2026-12-21
# Time complexity: O(n log n)
# Space complexity: O(n)
# Approach: Build a set of values, sort it, and replace the original array with the unique values.

class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        nums[:] = sorted(set(nums))
        return len(nums)
