# 67. Add Binary | Medium | 2025-09-24
# Time complexity: O(n+m)
# Space complexity: O(n+m)
# Approach: Parse both binary strings as integers, add them, and format the sum in binary.

class Solution:
    def addBinary(self, a, b):
        total = int(a, 2) + int(b, 2)
        return bin(total)[2:]
