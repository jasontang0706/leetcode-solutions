# 66. Plus One | Easy | 2025-09-20
# Time complexity: O(n) digit operations
# Space complexity: O(n)
# Approach: Convert the digits to an integer, add one, and convert the result back to a digit list.

class Solution:
    def plusOne(self, digits):
        number_list = list(map(str, digits))
        number_string = ''.join(number_list)
        number = int(number_string)
        number += 1
        stringVersion = str(number)
        digits = []
        for i in range(len(stringVersion)):
            pos = i
            digits.append(int(stringVersion[pos]))
            pos += 1
        return digits
