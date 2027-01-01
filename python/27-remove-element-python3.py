# 27. Remove Element | Easy | 2026-12-21
# Time complexity: O(n)
# Space complexity: O(n)
# Approach: Filter out the target value and replace the input list with the remaining elements.

class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        nums[:] = [x for x in nums if x != val]
        return len(nums)
