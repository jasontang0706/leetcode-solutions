# 2404. Most Frequent Even Element | Easy | 2025-10-09
# Time complexity: O(n)
# Space complexity: O(n)
# Approach: Count even values and return the smallest value among those with the highest frequency.

class Solution:
    def mostFrequentEven(self, nums):
        nums = [x for x in nums if x % 2 == 0]
        if len(nums) == 0:
            return -1
        number = {}
        for n in nums:
            if n not in number:
                number[n] = 1
            else:
                number[n] += 1
        if list(number.values()).count(max(number.values())) == 1:
            return max(number, key=number.get)
        else:
            j = max(number.values())
            d = {k: v for k, v in number.items() if v == j}
            return min(d)
