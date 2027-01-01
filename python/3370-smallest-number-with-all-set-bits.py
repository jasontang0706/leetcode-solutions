# 3370. Smallest Number With All Set Bits | Easy | 2025-10-29
# Time complexity: O(log n)
# Space complexity: O(log n)
# Approach: Convert to binary, replace zero bits with ones, and convert back to an integer.

class Solution:
    def smallestNumber(self, n):
        binary = str(bin(n)[2:])
        new_binary = binary.replace('0', '1')
        return int(new_binary, 2)
