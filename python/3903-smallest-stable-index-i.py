# 3903. Smallest Stable Index I | Easy | 2026-09-04
# Time complexity: O(n²)
# Space complexity: O(n)
# Approach: For each index, compare the maximum preceding value with the minimum of the remaining suffix.

class Solution:
    def firstStableIndex(self, nums, k):
        targetScore = k
        for i in range(len(nums)):
            number = nums[i]
            if i == 0:
                maxScore = number
            else:
                maxScore = max(nums[:i])
            minScore = min(nums[i:len(nums)])
            instability = maxScore - minScore
            if instability <= targetScore:
                return i
        return -1
