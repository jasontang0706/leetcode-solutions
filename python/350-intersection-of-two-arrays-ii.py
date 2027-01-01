# 350. Intersection of Two Arrays II | Easy | 2025-11-19
# Time complexity: O(mn)
# Space complexity: O(1) excluding output
# Approach: For each number in the first list, remove one matching occurrence from the second list.

class Solution:
    def intersect(self, nums1, nums2):
        returnList = []
        for number in nums1:
            if number in nums2:
                returnList.append(number)
                nums2.remove(number)
        return returnList
