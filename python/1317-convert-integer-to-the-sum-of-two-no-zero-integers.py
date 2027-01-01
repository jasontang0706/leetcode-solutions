# 1317. Convert Integer to the Sum of Two No-Zero Integers | Easy | 2025-09-08
# Time complexity: O(n log n)
# Space complexity: O(log n)
# Approach: Try successive first addends until neither addend contains a zero digit.

class Solution:
    def getNoZeroIntegers(self, n):
        i = 1
        for number in range(n):
            A = i
            B = n - i
            if '0' in str(A) or '0' in str(B):
                i += 1
                continue
            else:
                return A, B
