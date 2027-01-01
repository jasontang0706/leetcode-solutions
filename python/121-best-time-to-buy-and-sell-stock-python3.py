# 121. Best Time to Buy and Sell Stock | Easy | 2026-12-25
# Time complexity: O(n)
# Space complexity: O(1)
# Approach: Track the lowest price seen and the largest profit achievable at each subsequent price.

class Solution:
    def maxProfit(self, prices):
        maxProfit = 0
        lowestPrice = prices[0]
        for price in prices:
            if price < lowestPrice:
                lowestPrice = price
            profit = price - lowestPrice
            if profit > maxProfit:
                maxProfit = profit
        return maxProfit
