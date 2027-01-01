# 717. 1-bit and 2- bit Characters | Easy | 2025-11-17
# Time complexity: O(n)
# Space complexity: O(1)
# Approach: Advance by one or two positions according to each encoded character and check the final position.

class Solution:
    def isOneBitCharacter(self, bits):
        i = 0
        if len(bits) == 1:
            return True
        while i < len(bits) - 1:
            if bits[i] == 1:
                i += 2
            else:
                i += 1
            if i == len(bits) - 3:
                if bits[i] == 1:
                    return True
            if i == len(bits) - 2:
                if bits[i] == 1:
                    return False
                else:
                    return True
            if i == len(bits) - 1:
                return True
        return False
