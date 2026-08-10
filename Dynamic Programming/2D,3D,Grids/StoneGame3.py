


class Solution:
    def stoneGameIII(self, stoneValue: List[int]) -> str:

        n=len(stoneValue)
        dp=[-1]*n
        def solve(idx):
            if idx>=n:
                return 0 
            if dp[idx]!=-1:
                return dp[idx]

            one=stoneValue[idx]-solve(idx+1)
            two=sum(stoneValue[idx:idx+2]) - solve(idx+2)
            three=sum(stoneValue[idx:idx+3]) - solve(idx+3)

            dp[idx]= max(one,two,three)
            return dp[idx] 

        ans= solve(0)
        if ans>0:
            return "Alice"
        elif ans==0:
            return "Tie"
        else:
            return "Bob"


        