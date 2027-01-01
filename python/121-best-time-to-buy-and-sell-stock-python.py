# 121. Best Time to Buy and Sell Stock | Easy | 2025-10-14
# Time complexity: O(n)
# Space complexity: O(1)
# Approach: Track the lowest price so far and update the maximum profit at each price.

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
