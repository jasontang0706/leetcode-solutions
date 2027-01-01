# 442. Find All Duplicates in an Array | Medium | 2025-11-11
# Time complexity: O(n) average
# Space complexity: O(n)
# Approach: Track seen values and collect duplicates in a second set.

class Solution:
    def findDuplicates(self, nums):
        alreadySeen = set()
        seenAgain = set()
        for number in nums:
            if number not in alreadySeen:
                alreadySeen.add(number)
            else:
                seenAgain.add(number)
        return list(seenAgain)
