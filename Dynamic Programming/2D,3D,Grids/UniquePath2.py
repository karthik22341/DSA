

class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:

        m=len(obstacleGrid)
        n=len(obstacleGrid[0])
        dp=[[-1]*n for i in range(m)]

        if obstacleGrid[m-1][n-1] or obstacleGrid[0][0]:
            return 0 

        dp[m-1][n-1]=1

        def solve(row,col):
            if (row,col)==(m-1,n-1):
                return 1 
            
            if row>=m or col>=n or obstacleGrid[row][col] :
                return 0 
            
            if dp[row][col]!=-1:
                return dp[row][col]
            
            right=solve(row,col+1)
            down=solve(row+1,col) 
            dp[row][col]= right+down 
            return dp[row][col]

        
        return solve(0,0)


        