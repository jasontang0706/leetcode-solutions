# 290. Word Pattern | Easy | 2027-01-01
# Time complexity: O(n²)
# Space complexity: O(n)
# Approach: Map each pattern character to a word and check that no other character already uses that word.

class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        list_s = s.split()
        pattern_dictionary = {}
        if len(pattern) != len(list_s):
            return False
        for index, char in enumerate(pattern):
            if char not in pattern_dictionary.keys():
                if list_s[index] in pattern_dictionary.values():
                    return False
                else:
                    pattern_dictionary[char] = list_s[index]
            elif pattern_dictionary[char] != list_s[index]:
                return False
        return True
