# 2273. Find Resultant Array After Removing Anagrams | Easy | 2025-10-21
# Time complexity: O(n k log k)
# Space complexity: O(k) excluding output
# Approach: Compare sorted characters of adjacent words and keep words that differ from their predecessor.

class Solution:
    def removeAnagrams(self, words):
        result = [words[0]]
        for i in range(1, len(words)):
            if sorted(words[i]) != sorted(words[i - 1]):
                result.append(words[i])
        return result
