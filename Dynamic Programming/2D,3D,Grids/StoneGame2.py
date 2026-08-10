




class Solution:
    def stoneGameII(self, piles: List[int]) -> int:

        n=len(piles)

        dp=[[-1]*n*2 for i in range(n)]

        def solve(idx,M):
            if idx>=len(piles):
                return 0 

            if dp[idx][M]!=-1:
                return  dp[idx][M]
            
            ans=-float("inf")
            s=0
            for i in range(1,(2*M)+1):
                m=max(M,i)
                if idx+i>len(piles):
                    break
                s+=piles[idx+i-1]
                ans=max(ans,s-solve(idx+i,m))
            dp[idx][M]= ans 
            return  dp[idx][M]
        t1= solve(0,1)
        return (sum(piles)+t1)//2