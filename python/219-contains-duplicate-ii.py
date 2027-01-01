# 219. Contains Duplicate II | Easy | 2025-10-08
# Time complexity: O(n) average
# Space complexity: O(n)
# Approach: Store the most recent index of each value and check the distance when it repeats.

class Solution:
    def containsNearbyDuplicate(self, nums, k):
        seen = {}
        for i, n in enumerate(nums):
            if n not in seen:
                seen[n] = i
            else:
                if abs(i - seen[n]) <= k:
                    return True
                seen[n] = i
        return False
