
class Solution:
    def climbStairs(self, n: int) -> int:

        dp=[-1]*(n+1)

        def solve(steps):
            if steps >n:
                return 0 
            if steps==n:
                return 1 
            if dp[steps]!=-1:
                return dp[steps]
            dp[steps]=solve(steps+1)+solve(steps+2)
            return dp[steps]
        solve(0)
        return dp[0]

        

class Solution:
    def climbStairs(self, n: int):

        dp = [0] * (n + 2)

        dp[n] = 1
        dp[n + 1] = 0

        for steps in range(n - 1, -1, -1):
            dp[steps] = dp[steps + 1] + dp[steps + 2]

        return dp[0]