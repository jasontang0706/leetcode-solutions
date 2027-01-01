# 258. Add Digits | Easy | 2025-11-27
# Time complexity: O(log n) digit operations
# Space complexity: O(log n)
# Approach: Sum the decimal digits repeatedly until the result has one digit.

class Solution:
    def addDigits(self, num):
        s = 0
        while True:
            for number in str(num):
                s += int(number)
            if s < 10:
                return s
            else:
                num = s
                s = 0
                continue
