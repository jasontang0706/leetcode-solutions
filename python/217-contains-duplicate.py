# 217. Contains Duplicate | Easy | 2025-10-07
# Time complexity: O(n) average
# Space complexity: O(n)
# Approach: Insert values into a set and return true when a value is already present.

class Solution:
    def containsDuplicate(self, nums):
        alreadySeen = set()
        for number in nums:
            if number not in alreadySeen:
                alreadySeen.add(number)
            elif number in alreadySeen:
                return True
        return False
