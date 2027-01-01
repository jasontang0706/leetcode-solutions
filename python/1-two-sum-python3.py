# 1. Two Sum | Easy | 2026-12-30
# Time complexity: O(n²)
# Space complexity: O(1)
# Approach: Try every pair of indices until the second value equals the first value's complement.

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        for i, number in enumerate(nums):
            new_target = target - number
            for j, number in enumerate(nums):
                if number == new_target and i != j:
                    return [i, j]
