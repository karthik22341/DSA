
class Solution:
    def minCost(self, heights):
        # code here
        n=len(heights)
        dp=[-1]*(n)
        def solve(i):

            if i == 0:
                return 0
        
            one = float("inf")
            two = float("inf")
            
            if dp[i]!=-1:
                return dp[i]
        
            one = abs(heights[i] - heights[i-1]) + solve(i-1)
        
            if i>1:
                two = abs(heights[i] - heights[i-2]) + solve(i-2)
        
            dp[i]= min(one, two)
            return dp[i]
            
        return solve(n-1)
        


            
        


class Solution:
    def minCost(self, heights):
        # code here
        n=len(heights)
        dp=[-1]*(n)
        dp[0]=0
        
        for i in range(1,n):
            one=float("inf")
            two=float("inf")
            
            one=dp[i-1]+abs(heights[i]-heights[i-1]) 
            
            if i>1:
                two=dp[i-2]+abs(heights[i]-heights[i-2]) 
            dp[i]= min(one,two)
        return dp[-1]
            
            