# 1437. Check If All 1's Are at Least Length K Places Away | Easy | 2025-11-18
# Time complexity: O(n)
# Space complexity: O(n)
# Approach: Collect the indices of ones and check the gap between consecutive indices.

class Solution:
    def kLengthApart(self, nums, k):
        indexes = []
        for i, n in enumerate(nums):
            if n == 1:
                indexes.append(i)
        i = 0
        while i < len(indexes) - 1:
            if abs(indexes[i + 1] - indexes[i] - 1) < k:
                return False
            i += 1
        return True
