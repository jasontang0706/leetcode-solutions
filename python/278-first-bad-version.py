# 278. First Bad Version | Easy | 2027-01-01
# Time complexity: O(log n)
# Space complexity: O(1)
# Approach: Binary search the version range using the provided isBadVersion API.

class Solution:
    def firstBadVersion(self, n: int) -> int:
        left = 1
        right = n
        while left < right:
            middle = int((left + right) / 2)
            if isBadVersion(middle):
                right = middle
            else:
                left = middle + 1
        return left
