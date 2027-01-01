# 2410. Maximum Matching of Players With Trainers | Medium | 2025-10-16
# Time complexity: O(p log p + t log t)
# Space complexity: O(p+t)
# Approach: Sort players and trainers, then greedily match each player with the first suitable trainer.

class Solution:
    def matchPlayersAndTrainers(self, players, trainers):
        i = j = 0
        players.sort()
        trainers.sort()
        while i < len(players) and j < len(trainers):
            if players[i] <= trainers[j]:
                i += 1
            j += 1
        return i
