# 231. Power of Two | Easy | 2025-11-04
# Time complexity: O(log n)
# Space complexity: O(log n)
# Approach: Convert the number to binary and check that it contains exactly one set bit.

class Solution:
    def isPowerOfTwo(self, n):
        if n == 1:
            return True
        if n < 0:
            return False
        if str(bin(n)).count('1') == 1:
            return True
        else:
            return False
