# 2553. Separate the Digits in an Array | Easy | 2026-04-01
# Time complexity: O(D²) worst case
# Space complexity: O(D)
# Approach: Convert numbers to a combined string, then convert each character back to a digit.

class Solution:
    def separateDigits(self, nums):
        stringNums = ''
        for item in nums:
            stringNums += str(item).strip(',')
        returnList = []
        for digit in stringNums:
            returnList.append(int(digit))
        return returnList
