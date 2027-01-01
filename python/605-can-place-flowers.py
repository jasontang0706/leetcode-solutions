# 605. Can Place Flowers | Easy | 2025-12-16
# Time complexity: O(n)
# Space complexity: O(1)
# Approach: Plant in empty positions with empty neighbors, marking each placement in the flowerbed.

class Solution:
    def canPlaceFlowers(self, flowerbed, n):
        flowersPlanted = 0
        if len(flowerbed) > 1:
            if flowerbed[0] == 0 and flowerbed[1] == 0:
                flowersPlanted += 1
                flowerbed[0] = 1
            lastIndex = len(flowerbed) - 1
            if flowerbed[lastIndex] == 0 and flowerbed[lastIndex - 1] == 0:
                flowersPlanted += 1
                flowerbed[lastIndex] = 1
            for i, spot in enumerate(flowerbed):
                if spot == 0 and flowerbed[i - 1] == 0 and flowerbed[i + 1] == 0:
                    flowersPlanted += 1
                    flowerbed[i] = 1
            return flowersPlanted >= n
        else:
            if flowerbed[0] == 0:
                return n <= 1
            elif flowerbed[0] == 1:
                return n < 1
