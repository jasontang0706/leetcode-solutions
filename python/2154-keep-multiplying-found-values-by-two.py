# 2154. Keep Multiplying Found Values by Two | Easy | 2025-11-21
# Time complexity: O(n log V)
# Space complexity: O(1)
# Approach: Repeatedly double the current value while the doubled value occurs in the list. V denotes the largest value reached.

class Solution:
    def findFinalValue(self, nums, original):
        multiplier = 2
        number = original
        if original not in nums:
            return original
        while True:
            if number * multiplier in nums:
                number = number * multiplier
            else:
                break
        return number * 2
