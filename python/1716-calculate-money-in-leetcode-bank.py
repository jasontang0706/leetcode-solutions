# 1716. Calculate Money in Leetcode Bank | Easy | 2025-09-08
# Time complexity: O(n)
# Space complexity: O(1)
# Approach: Simulate daily deposits, increasing the starting deposit after each week.

class Solution:
    def totalMoney(self, n):
        depositToday = 0
        total = 0
        week = 0
        daysRemainder = n % 7
        for x in range(n):
            depositToday += 1
            total = total + depositToday
            day = x + 1
            if day % 7 == 0:
                week += 1
                depositToday = 0 + week
                day = 0
                continue
        return total
