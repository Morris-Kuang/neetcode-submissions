class Solution:
    def climbStairs(self, n: int) -> int:
        """
        recursive case - backtracking
        O(2^n) too big!

        DP - Every tree on the right side basically duplicates!
        Approach 1 use top down, leverage cache (dict) to store the result
        最關鍵的改變是：不要用 self.res 全域累加答案，
        而是讓每一層 recursion 回傳「從目前位置出發，有幾種方法可以抵達終點」
        
        => O(n) since every starting point is calculated only once
        """
        
        # to store the ways after that cumulative steps
        cache = {}

        def dfs(cumulated):
            if cumulated > n:
                return 0
            if cumulated == n:
                return 1

            # check cache
            if cumulated in cache:
                return cache[cumulated]
            
            # recursive case + store result: total ways = dfs(1step) + dfs(2steps)  
            cache[cumulated] = (dfs(cumulated + 1) + dfs(cumulated + 2))
            
            return cache[cumulated]

        return dfs(0)