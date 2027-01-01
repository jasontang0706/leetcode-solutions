# 88. Merge Sorted Array | Easy | 2025-10-27
# Time complexity: O((m+n) log(m+n))
# Space complexity: O(m+n)
# Approach: Combine the populated entries of the first list with the second list and sort them.

class Solution:
    def merge(self, nums1, m, nums2, n):
        nums1[:] = nums1[:m] + nums2
        nums1[:] = sorted(nums1)
