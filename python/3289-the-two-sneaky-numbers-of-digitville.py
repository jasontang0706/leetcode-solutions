# 3289. The Two Sneaky Numbers of Digitville | Easy | 2025-11-11
# Time complexity: O(n) average
# Space complexity: O(n)
# Approach: Track seen numbers and collect values encountered a second time.

class Solution:
    def getSneakyNumbers(self, nums):
        alreadySeen = set()
        seenAgain = set()
        for number in nums:
            if number not in alreadySeen:
                alreadySeen.add(number)
            else:
                seenAgain.add(number)
        return list(seenAgain)
