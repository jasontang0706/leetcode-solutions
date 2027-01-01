# 1523. Count Odd Numbers in an Interval Range | Easy | 2025-12-07
# Time complexity: O(1)
# Space complexity: O(1)
# Approach: Find the first and last odd endpoints and count the odd integers between them.

class Solution:
    def countOdds(self, low, high):
        if low % 2 != 0:
            odd1 = low
        else:
            odd1 = low + 1
        if high % 2 != 0:
            odd2 = high
        else:
            odd2 = high - 1
        return (odd2 - odd1) // 2 + 1
