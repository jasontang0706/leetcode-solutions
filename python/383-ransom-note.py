# 383. Ransom Note | Easy | 2026-12-28
# Time complexity: O(mn)
# Space complexity: O(m+n)
# Approach: Remove each required character from a list of magazine characters, failing if one is missing.

class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        if ransomNote == magazine:
            return True
        elif len(ransomNote) > len(magazine):
            return False
        magazine_list = list(magazine)
        for char in list(ransomNote):
            if char in magazine_list:
                magazine_list.remove(char)
            else:
                return False
        return True
