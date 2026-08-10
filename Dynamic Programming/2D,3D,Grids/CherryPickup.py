

class Solution:
    def cherryPickup(self, grid: List[List[int]]) -> int:
        n=len(grid)

        dp=[[[-1]*n for i in range(n)] for j in range(n)]

        def solve(row1,col1,row2):
            col2=row1+col1-row2

            if row1 >=n or row2>=n or col1>=n or col2>=n :
                return float("-inf")
            
            if col2<0:
                return float("-inf")

            if grid[row1][col1]==-1 or grid[row2][col2]==-1:
                return float("-inf")

            if dp[row1][col1][row2]!=-1:
                return dp[row1][col1][row2]

            cherries=grid[row1][col1]

            if (row1,col1) != (row2,col2):
                cherries+=grid[row2][col2]
            

            if (row1,col1)== (n-1,n-1)  :
                return cherries

            one=solve(row1,col1+1,row2)
            two=solve(row1+1,col1,row2)
            three=solve(row1,col1+1,row2+1)
            four=solve(row1+1,col1,row2+1)

            dp[row1][col1][row2]= max(one,two,three,four)+cherries
            return dp[row1][col1][row2]
        return max(0,solve(0,0,0))

            



     
 
        






       



            


            
        