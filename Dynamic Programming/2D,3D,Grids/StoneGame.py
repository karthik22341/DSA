


class Solution:
    def stoneGame(self, piles: List[int]) -> bool:


        dp=[[[-1]*2 for j in range(len(piles))] for i in range(len(piles))]


        def game(low,high,turn):
            if low>high:
                return [0,0]

            if dp[low][high][turn]!=-1:
                return dp[low][high][turn]
            
            if turn:
                temp1=game(low+1,high,0)
                temp2=game(low,high-1,0) 
                if piles[low]+temp1[0]>=piles[high]+temp2[0]:
                    dp[low][high][turn]= [piles[low]+temp1[0],temp1[1]]
                    return dp[low][high][turn]
                else:
                    dp[low][high][turn]= [piles[high]+temp2[0],temp2[1]]
                    return dp[low][high][turn]
            
            if not turn :
                temp1=game(low+1,high,1)
                temp2=game(low,high-1,1) 
                if piles[low]+temp1[1]>=piles[high]+temp2[1]:
                    dp[low][high][turn]= [temp1[0],piles[low]+temp1[1]]
                    return dp[low][high][turn]
                else:
                    dp[low][high][turn]= [temp2[0],piles[high]+temp2[1]]
                    return dp[low][high][turn]
        ans=game(0,len(piles)-1,1)

        return ans[0]>ans[1]


class Solution:
    def stoneGame(self, piles: List[int]) -> bool:

        n=len(piles)
        dp=[[-1]*n for i in range(n)]
        def game(low,high):

            if low>high:
                return 0 

            if dp[low][high]!=-1:
                return dp[low][high]
            
            left=piles[low]-game(low+1,high)
            right=piles[high]-game(low,high-1)

            dp[low][high]= max(left,right)
            return dp[low][high]

        return game(0,n-1)>0


       