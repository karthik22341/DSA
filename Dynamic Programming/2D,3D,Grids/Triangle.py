

class Solution:
    def minimumTotal(self, triangle: List[List[int]]) -> int:

        dp=[[-1]*len(triangle[i]) for i in range(len(triangle))]

        def solve(row,col):

            if row == len(triangle) -1:
                return triangle[row][col]

            
            if dp[row][col]!=-1:
                return dp[row][col]
           
            s1=triangle[row][col]+solve(row+1,col)
            s2=triangle[row][col]+solve(row+1,col+1)

            dp[row][col]=min(s1,s2)
            return dp[row][col]
            
        return solve(0,0)

        



class Solution:
    def minimumTotal(self, triangle: List[List[int]]) -> int:

        dp=[[-1]*len(triangle[i]) for i in range(len(triangle))]

        for i in range(len(triangle[-1])):
            dp[-1][i]=triangle[-1][i]

        for row in range(len(triangle)-2,-1,-1):
            for col in range(len(triangle[row])-1,-1,-1):

                s1=triangle[row][col]+dp[row+1][col]
                s2=triangle[row][col]+dp[row+1][col+1]

                dp[row][col]=min(s1,s2)

        return dp[0][0]

        