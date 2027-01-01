# 455. Assign Cookies | Easy | 2025-10-16
# Time complexity: O(g log g + s log s)
# Space complexity: O(g+s)
# Approach: Sort both lists and greedily match the smallest available cookie to each child.

class Solution:
    def findContentChildren(self, g, s):
        i = j = 0
        g.sort()
        s.sort()
        while i < len(g) and j < len(s):
            if g[i] <= s[j]:
                i += 1
            j += 1
        return i
