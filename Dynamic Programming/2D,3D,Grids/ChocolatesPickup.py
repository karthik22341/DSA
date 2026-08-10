


class Solution:
    def maxChocolate(self, grid):
        # code here
        m=len(grid)
        n=len(grid[0])
        
        dp=[[[-1]*n for i in range(n)]  for k in range(m)]
        
        def solve(r1,c1,c2):
            r2=r1
            
            if c1<0 or c1>=n or c2<0 or c2>=n:
                return float("-inf")
            
            if dp[r1][c1][c2]!=-1:
                return dp[r1][c1][c2]
                
            chocolates=grid[r1][c1]
            
            if (r1,c1 )!= (r2,c2):
                chocolates+=grid[r2][c2]
                
                
            if r1==m-1 and r2==m-1:
                return chocolates
                
            best=float("-inf")
            
            for dc1 in (-1,0,1):
                for dc2 in (-1,0,1):
                    best=max(best,solve(r1+1,c1+dc1,c2+dc2))
            
            
            dp[r1][c1][c2]= best+chocolates
            return dp[r1][c1][c2]
            
        return solve(0,0,n-1)

        # from line 30 to 37 you can replace this code 
        #     one=solve(r1+1,c1-1,c2-1)
        #     two=solve(r1+1,c1-1,c2)
        #     three=solve(r1+1,c1-1,c2+1)
        #     four=solve(r1+1,c1,c2-1)
        #     five=solve(r1+1,c1,c2)
        #     six=solve(r1+1,c1,c2+1)
        #     seven=solve(r1+1,c1+1,c2-1)
        #     eight=solve(r1+1,c1+1,c2)
        #     nine=solve(r1+1,c1+1,c2+1) 
            
        #     dp[r1][c1][c2]= max(one,two,three,four,five,six,seven,eight,nine)+chocolates
            
        
        
        
        
        