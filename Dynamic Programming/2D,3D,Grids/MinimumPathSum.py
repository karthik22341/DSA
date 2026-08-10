


class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        m=len(grid) 
        n=len(grid[0])

        dp=[[-1]*n for i in range(m)]

        def solve(row,col):
            if( row,col) == (m-1,n-1):
                return grid[row][col]
            
            if row>=m or col>=n:
                return float("inf")
            
            if dp[row][col]!=-1:
                return dp[row][col]
            
            right=grid[row][col]+ solve(row,col+1)
            down=grid[row][col]+ solve(row+1,col) 

            dp[row][col]= min(right,down)
            return dp[row][col]

        return solve(0,0)
            


        



class Solution:
def minPathSum(self, grid: List[List[int]]) -> int:
    m=len(grid) 
    n=len(grid[0])

    dp=[[-1]*n for i in range(m)]

    for row in range(m-1,-1,-1):
        for col in range(n-1,-1,-1):
            if (row,col) == (m-1,n-1):
                dp[row][col]= grid[row][col] 
                continue 

            right=float("inf")
            down=float("inf")

            if col+1<n:
                right=grid[row][col]+ dp[row][col+1]
            if row+1<m:
                down=grid[row][col]+ dp[row+1][col] 

            dp[row][col]= min(right,down)

    return dp[0][0]
            


        