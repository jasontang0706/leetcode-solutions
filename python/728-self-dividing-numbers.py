# 728. Self Dividing Numbers | Easy | 2026-05-05
# Time complexity: O(r d)
# Space complexity: O(d) excluding output
# Approach: Check each number in the range for nonzero digits that divide it evenly.

class Solution:
    def selfDividingNumbers(self, left, right):
        returnList = []
        for number in range(left, right + 1):
            selfDividing = False
            for char in str(number):
                digit = int(char)
                if digit == 0 or number % digit != 0:
                    break
            else:
                selfDividing = True
            if selfDividing:
                returnList.append(number)
        return returnList
