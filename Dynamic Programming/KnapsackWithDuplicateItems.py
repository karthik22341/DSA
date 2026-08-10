

class Solution:
    def knapSack(self, val, wt, capacity):
        # code here
        
        dp=[[-1]*(capacity+1) for i in range(len(val))]
        
        def solve(idx,weight):
            
            if idx==len(val):
                return 0
                
            if dp[idx][weight]!=-1:
                return dp[idx][weight]
            
            take=0
            if weight+wt[idx]<=capacity:
                take=val[idx]+solve(idx,weight+wt[idx])
            nottake=solve(idx+1,weight)
            dp[idx][weight]= max(take,nottake) 
            return dp[idx][weight]
            
        return solve(0,0)
            


class Solution:
    def knapSack(self, val, wt, capacity):
        # code here
        n=len(val)
        dp=[[-1]*(capacity+1) for i in range(n+1)]
        
        for i in range(capacity+1):
            dp[n][i]=0
        
        for idx in range(n-1,-1,-1):
            for weight in range(capacity,-1,-1):
        
                take=0
                if weight+wt[idx]<=capacity:
                    take=val[idx]+dp[idx][weight+wt[idx]]
                nottake=dp[idx+1][weight]
                dp[idx][weight]= max(take,nottake) 

            
        return dp[0][0]
            
            