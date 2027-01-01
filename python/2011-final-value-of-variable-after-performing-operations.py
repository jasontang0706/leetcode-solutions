# 2011. Final Value of Variable After Performing Operations | Easy | 2025-10-20
# Time complexity: O(n)
# Space complexity: O(1)
# Approach: Increment or decrement a running value according to each operation.

class Solution:
    def finalValueAfterOperations(self, operations):
        x = 0
        for operation in operations:
            if "+" in operation:
                x += 1
            else:
                x -= 1
        return x
