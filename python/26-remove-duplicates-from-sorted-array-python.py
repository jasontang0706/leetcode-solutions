# 26. Remove Duplicates from Sorted Array | Easy | 2025-09-23
# Time complexity: O(n²)
# Space complexity: O(n)
# Approach: Collect values not already in the list, then replace the input with the unique values.

class Solution:
    def removeDuplicates(self, nums):
        seen = []
        for x in nums:
            if x not in seen:
                seen.append(x)
        nums[:] = seen
        return len(seen)
