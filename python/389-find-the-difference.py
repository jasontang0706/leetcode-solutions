# 389. Find the Difference | Easy | 2025-10-06
# Time complexity: O(n²)
# Space complexity: O(n)
# Approach: Remove matching characters from a list of the first string’s letters and collect unmatched letters.

class Solution:
    def findTheDifference(self, s, t):
        listLetters = []
        addedLetters = ''
        for letter in s:
            listLetters.append(letter)
        for letter in t:
            if letter not in listLetters:
                addedLetters += letter
            else:
                listLetters.remove(letter)
        return addedLetters
