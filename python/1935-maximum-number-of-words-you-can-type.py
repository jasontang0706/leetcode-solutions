# 1935. Maximum Number of Words You Can Type | Easy | 2025-09-22
# Time complexity: O(n+bw)
# Space complexity: O(n+b)
# Approach: Split the text into words and count those whose letters do not intersect the broken letters. Here w is the number of words and b is the number of broken letters.

class Solution:
    def canBeTypedWords(self, text, brokenLetters):
        number = 0
        for x in text.split():
            if not set(x) & set(brokenLetters):
                number += 1
        return number
