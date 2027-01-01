# 3010. Divide an Array Into Subarrays With Minimum Cost I | Easy | 2026-02-01
# Time complexity: O(n)
# Space complexity: O(n)
# Approach: Take the first element and the two smallest elements in the remaining slice.

class Solution:
    def minimumCost(self, nums):
        nums1 = nums[1:]
        nums2 = nums[1:]
        num1 = min(nums1)
        nums2.remove(num1)
        num2 = min(nums2)
        return nums[0] + num1 + num2
