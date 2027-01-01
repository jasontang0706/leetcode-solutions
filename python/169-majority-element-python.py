# 169. Majority Element | Easy | 2025-10-09
# Time complexity: O(n) average
# Space complexity: O(n)
# Approach: Count each value in a dictionary and return the one with the largest count.

class Solution:
    def majorityElement(self, nums):
        number = {}
        for n in nums:
            if n in number:
                number[n] += 1
            else:
                number[n] = 1
        return max(number, key=number.get)
