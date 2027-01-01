# 169. Majority Element | Easy | 2026-12-24
# Time complexity: O(n)
# Space complexity: O(1)
# Approach: Use Boyer–Moore voting to cancel differing values and retain the majority candidate.

class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        candidate = None
        count = 0
        for num in nums:
            if count == 0:
                candidate = num
            if num == candidate:
                count += 1
            else:
                count -= 1
        return candidate
