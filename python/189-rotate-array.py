# 189. Rotate Array | Medium | 2026-12-25
# Time complexity: O(n)
# Space complexity: O(n)
# Approach: Reduce the rotation count modulo the array length and rebuild the list from two slices.

class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        k %= len(nums)
        to_rotate = nums[-k:]
        nums[:] = to_rotate + nums[0:-k]
