class Solution:
    def tribonacci(self, n: int) -> int:
        """
        bottom up: starting from n == 3
        """
        
        curr = 1
        p = 1
        pp = 0

        if n == 0: return 0
        if n == 1: return 1
        if n == 2: return 1

        for i in range(3, n+1):
            curr, p, pp = curr + p + pp, curr, p 
        
        return curr