# 3461. Check If Digits Are Equal in String After Operations I | Easy | 2025-10-23
# Time complexity: O(n²)
# Space complexity: O(n)
# Approach: Repeatedly replace adjacent digits with their sum modulo ten until two digits remain.

class Solution:
    def hasSameDigits(self, s):
        ns = ''
        if len(s) == 1:
            return True
        else:
            while len(s) != 2:
                for a, b in zip(s, s[1:]):
                    x = (int(a) + int(b)) % 10
                    ns += str(x)
                s = ns
                ns = ''
            if s[0] == s[1]:
                return True
            else:
                return False
