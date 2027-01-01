# 1431. Kids With the Greatest Number of Candies | Easy | 2025-12-18
# Time complexity: O(n)
# Space complexity: O(n)
# Approach: Find the greatest candy count and compare each child’s increased count against it.

class Solution:
    def kidsWithCandies(self, candies, extraCandies):
        greatest = max(candies)
        r = []
        for kid in candies:
            if kid + extraCandies >= greatest:
                r.append(True)
            else:
                r.append(False)
        return r
