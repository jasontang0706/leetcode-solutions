# 58. Length of Last Word | Easy | 2025-12-03
# Time complexity: O(n²)
# Space complexity: O(n)
# Approach: Trim trailing spaces and count characters backward until the preceding space.

class Solution:
    def lengthOfLastWord(self, s):
        space = 0
        s = s.rstrip()
        for x in reversed(s):
            if " " in s:
                if x == " ":
                    return space
                space += 1
            else:
                return len(s)
