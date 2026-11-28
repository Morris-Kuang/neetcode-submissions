class Solution:
    def climbStairs(self, n: int) -> int:
        """
        Approach 2: Bottom up
        start case - dp[@step4] = 1, dp[@step3] = 2
        target = dp[0]
        dp[n] = dp[n+1] + dp[n+2]

        edge case: n = 1
        """
        if n == 1:
            return 1

        next1, next2 = 2, 1

        for i in range(n-3, -1, -1):
            temp = next1 + next2
            next2 = next1
            next1 = temp
        
        return next1

