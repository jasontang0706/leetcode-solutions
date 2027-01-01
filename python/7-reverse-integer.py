# 7. Reverse Integer | Medium | 2026-05-01
# Time complexity: O(d²) worst case
# Space complexity: O(d)
# Approach: Reverse the decimal digits as a string, restore the sign, and check the 32-bit range.

class Solution:
    def reverse(self, x):
        negative = False
        if x < 0:
            negative = True
        x = abs(x)
        newNumber = ""
        for number in reversed(str(x)):
            newNumber += number
        newNumber = newNumber.lstrip('0')
        if newNumber == "":
            return 0
        if negative == True:
            newNumber = "-" + newNumber
        if int(newNumber) < (1 << 31) - 1 and int(newNumber) > -(1 << 31):
            return int(newNumber)
        else:
            return 0
