


class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:

        dp=[-1]*(amount+1)
        def solve(s):
            if s==amount:
                return 0

            if dp[s]!=-1:
                return dp[s]
            
            ans=float("inf")
            for coin in coins:
                if coin+s<=amount:
                    ans=min(ans,1+solve(coin+s))
            dp[s]=ans
            return dp[s]

        ans= solve(0) 
        if ans==float("inf"):
            return -1
        return ans 
            


class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:

        dp=[-1]*(amount+1)
        dp[amount]=0
        for s in range(amount,-1,-1):

            if s==amount:
                dp[amount]=0
                continue
            
            ans=float("inf")
            for coin in coins:
                if coin+s<=amount:
                    ans=min(ans,1+dp[coin+s])
            dp[s]=ans

        ans= dp[0]
        if ans==float("inf"):
            return -1
        return ans 
            





        




        