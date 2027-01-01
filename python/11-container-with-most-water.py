# 11. Container With Most Water | Medium | 2026-02-01
# Time complexity: O(n)
# Space complexity: O(1)
# Approach: Use two pointers and move the shorter boundary inward after measuring the current area.

class Solution:
    def maxArea(self, height):
        i = 0
        j = len(height) - 1
        largest = 0
        while i != j:
            l1 = height[i]
            l2 = height[j]
            w = (j - i) * min(l1, l2)
            if w > largest:
                largest = w
            if l1 > l2:
                j -= 1
            else:
                i += 1
        return largest
