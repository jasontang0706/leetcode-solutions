# 88. Merge Sorted Array | Easy | 2026-12-21
# Time complexity: O((m+n) log(m+n))
# Space complexity: O(m+n)
# Approach: Concatenate the populated part of the first array with the second, then sort in place.

class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        nums1[:] = nums1[:m] + nums2
        nums1[:] = sorted(nums1)
