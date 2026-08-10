


class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp=[[-1]*n for i in range(m)]

        def solve(row,col):
            if (row,col)==(m-1,n-1):
                return 1 
            if row>=m or col>=n:
                return 0 
            if dp[row][col]!=-1:
                return dp[row][col]
            right=solve(row,col+1)
            down=solve(row+1,col) 
            dp[row][col]= right+down 
            return  dp[row][col]

        return solve(0,0)



class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp=[[-1]*n for i in range(m)]
        dp[m-1][n-1]=1

        for row in range(m-1,-1,-1):
            for col in range(n-1,-1,-1):

                if (row,col)==(m-1,n-1):
                    continue

                right=0 
                down=0 

                if col+1<n:
                    right=dp[row][col+1]
                if row+1<m:
                    down=dp[row+1][col] 
                    
                dp[row][col]= right+down 
               

        return dp[0][0]


        
      

        
      