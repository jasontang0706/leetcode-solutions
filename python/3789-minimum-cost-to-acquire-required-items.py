# 3789. Minimum Cost to Acquire Required Items | Medium | 2026-10-06
# Time complexity: O(1)
# Space complexity: O(1)
# Approach: Compare the combined item cost with individual costs and use the cheaper combination for the required quantities.

class Solution:
    def minimumCost(self, cost1, cost2, costBoth, need1, need2):
        if need1 == 0 and need2 == 0:
            return 0
        elif costBoth < cost1 + cost2:
            if costBoth > cost1 and need1 > need2:
                return costBoth * need2 + cost1 * (need1 - need2)
            elif costBoth > cost2 and need2 > need1:
                return costBoth * need1 + cost2 * (need2 - need1)
            return costBoth * max(need1, need2)
        else:
            return cost1 * need1 + cost2 * need2
