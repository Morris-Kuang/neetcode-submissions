class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        """
        bottom up: from destination and count cost backwards
        starting case: end - 1, end 
        choice = min(end - 1, end)

        [1, 2, 3, 4, 6, 5, 7, 8]
        """
        n = len(cost)
        res = 0

        if n == 2:
            return min(cost[0], cost[1])
        
        for i in range(n-3, -1, -1):
           
            former, latter = cost[i+1], cost[i+2]
            cost[i] += min(former, latter)

        return min(cost[0], cost[1])