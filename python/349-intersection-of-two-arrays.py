# 349. Intersection of Two Arrays | Easy | 2025-11-19
# Time complexity: O(m+n) average
# Space complexity: O(m+n)
# Approach: Build sets for both arrays and collect values present in both.

class Solution:
    def intersection(self, nums1, nums2):
        alreadySeen1 = set(nums1)
        alreadySeen2 = set(nums2)
        returnList = []
        for number in alreadySeen1:
            if number in alreadySeen2:
                returnList.append(number)
        return returnList
