# 283. Move Zeroes | Easy | 2025-12-18
# Time complexity: O(n²)
# Space complexity: O(1)
# Approach: Remove each encountered zero and append it to the end of the list.

class Solution:
    def moveZeroes(self, nums):
        for number in nums:
            if number == 0:
                nums.remove(number)
                nums.append(0)
