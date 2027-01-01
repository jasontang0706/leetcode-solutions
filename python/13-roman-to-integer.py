# 13. Roman to Integer | Easy | 2025-09-05
# Time complexity: O(n)
# Space complexity: O(1)
# Approach: Scan right to left, subtracting a numeral when it is smaller than the one to its right.

class Solution:
    def romanToInt(self, s):
        roman_numeral = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
        final = 0
        next = 0
        for letter in reversed(s):
            converted = roman_numeral[letter]
            if converted < next:
                final -= converted
            else:
                final += converted
            next = converted
        return final
