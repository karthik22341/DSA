


class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:

        dp=[[-1]*len(text2) for i in range(len(text1))]

        def solve(idx1,idx2):

            if idx1<0 or idx2<0 :
                return 0 

            if dp[idx1][idx2]!=-1:
                return dp[idx1][idx2]

            if text1[idx1]==text2[idx2]:
                dp[idx1][idx2]= 1+solve(idx1-1,idx2-1)
            else:
                one=solve(idx1-1,idx2) 
                two=solve(idx1,idx2-1) 
                dp[idx1][idx2]= max(one,two)
            return dp[idx1][idx2]

        return solve(len(text1)-1,len(text2)-1)
            

        


class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:

        m=len(text1)
        n=len(text2)

        dp=[[0]*(n+1) for i in range(m+1)]
       
        for idx1 in range(1,m+1):
            for idx2 in range(1,n+1):

                if text1[idx1-1]==text2[idx2-1]:
                    dp[idx1][idx2]= 1+dp[idx1-1][idx2-1]
                else:
                    one=dp[idx1-1][idx2]
                    two=dp[idx1][idx2-1]
                    dp[idx1][idx2]= max(one,two)

        return dp[m][n]
            

        