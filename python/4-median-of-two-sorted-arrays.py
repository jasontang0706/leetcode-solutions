# 4. Median of Two Sorted Arrays | Hard | 2025-11-21
# Time complexity: O((m+n) log(m+n))
# Space complexity: O(m+n)
# Approach: Combine and sort the arrays, then select or average the middle values.

class Solution:
    def findMedianSortedArrays(self, nums1, nums2):
        nums1 += nums2
        nums1.sort()
        if len(nums1) % 2 == 0:
            median = float(nums1[len(nums1) // 2] + nums1[len(nums1) // 2 - 1]) / 2
            return median
        else:
            return nums1[len(nums1) // 2]
