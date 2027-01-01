# 20. Valid Parentheses | Easy | 2025-10-16
# Time complexity: O(n)
# Space complexity: O(n)
# Approach: Use a stack to match closing brackets with the most recent opening bracket.

class Solution:
    def isValid(self, s):
        Brackets = {'(': ')', '{': '}', '[': ']'}
        stack = []
        if not s or len(s) == 1:
            return False
        for b in s:
            if b in Brackets:
                stack.append(b)
            else:
                if not stack:
                    return False
                top = stack.pop()
                if Brackets[top] != b:
                    return False
        return not stack
