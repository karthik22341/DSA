

def ninjaTraining(n: int, points: List[List[int]]) -> int:
    dp=[[-1]*3 for i in range(len(points))]

    def solve(row,col):
        if row==len(points)-1:
            return points[row][col]

        if dp[row][col]!=-1:
            return dp[row][col]

        max_points=0
        for j in range(3):
            if j!=col:
                one=points[row][col]+solve(row+1,j)
                max_points=max(max_points,one) 
        dp[row][col]= max_points
        return dp[row][col]
    l=[]
    l.append(solve(0,0))
    l.append(solve(0,1))
    l.append(solve(0,2))
    return max(l)




def ninjaTraining(n: int, points: List[List[int]]) -> int:
    dp = [[-1] * 3 for _ in range(n)]

    for i in range(3):
        dp[-1][i] = points[-1][i]

    for row in range(n - 2, -1, -1):
        for col in range(3):
            max_points = 0
            for j in range(3):
                if j != col:
                    max_points = max(max_points,
                                     points[row][col] + dp[row + 1][j])
            dp[row][col] = max_points

    return max(dp[0])