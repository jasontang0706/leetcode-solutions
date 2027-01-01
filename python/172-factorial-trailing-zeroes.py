# 172. Factorial Trailing Zeroes | Medium | 2025-09-29
# Time complexity: O(n² log n) rough upper bound
# Space complexity: O(n log n)
# Approach: Compute the factorial and count its trailing zero digits by scanning backward. Large-integer arithmetic and conversion costs depend on the Python runtime.

class Solution:
    def trailingZeroes(self, n):
        import math
        n = math.factorial(n)
        numberOfZeros = 0
        for number in reversed(str(n)):
            if number == "0":
                numberOfZeros += 1
            else:
                return numberOfZeros
