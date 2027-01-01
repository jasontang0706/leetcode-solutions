# 345. Reverse Vowels of a String | Easy | 2025-12-17
# Time complexity: O(n)
# Space complexity: O(n)
# Approach: Move pointers inward to locate vowels, then swap them in a mutable character list.

class Solution:
    def reverseVowels(self, s):
        vowels = ('a', 'e', 'i', 'o', 'u')
        inputList = list(s)
        start = 0
        end = len(s) - 1
        while start < end:
            if inputList[start].lower() not in vowels:
                start += 1
            if inputList[end].lower() not in vowels:
                end -= 1
            if inputList[start].lower() in vowels:
                if inputList[end].lower() in vowels:
                    inputList[start], inputList[end] = inputList[end], inputList[start]
                    start += 1
                    end -= 1
        return ''.join(inputList)
