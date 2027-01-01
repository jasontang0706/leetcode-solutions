# 1518. Water Bottles | Easy | 2025-10-08
# Time complexity: O(n)
# Space complexity: O(1)
# Approach: Count the initial bottles and repeatedly exchange empties for additional drinks.

class Solution:
    def numWaterBottles(self, numBottles, numExchange):
        exchangedBottles = 0
        numberOfDrink = 0
        for bottle in range(numBottles):
            numberOfDrink += 1
        while numBottles // numExchange != 0:
            numberOfDrink += numBottles // numExchange
            numBottles = (numBottles // numExchange) + (numBottles % numExchange)
        else:
            return numberOfDrink
