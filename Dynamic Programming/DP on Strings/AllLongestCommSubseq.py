
# VERY IMPORTANT

class Solution:
    def allLCS(self, s1, s2):

        m=len(s1)
        n=len(s2)

        dp=[[0]*(n+1) for i in range(m+1)]
       
        for idx1 in range(1,m+1):
            for idx2 in range(1,n+1):

                if s1[idx1-1]==s2[idx2-1]:
                    dp[idx1][idx2]= 1+dp[idx1-1][idx2-1]
                else:
                    one=dp[idx1-1][idx2]
                    two=dp[idx1][idx2-1]
                    dp[idx1][idx2]= max(one,two)

        memo={}
        def solve(idx1,idx2):
            if idx1==0 or idx2==0:
                return {""}
            
            if (idx1,idx2) in memo:
                return memo[(idx1,idx2)]
            
            if s1[idx1-1]==s2[idx2-1]:
                ans=solve(idx1-1,idx2-1)
                memo[(idx1,idx2)]= {x+s1[idx1-1] for x in ans}
                return memo[(idx1,idx2)]
            
            if dp[idx1][idx2-1]>dp[idx1-1][idx2]:
                memo[(idx1,idx2)]= solve(idx1,idx2-1)
                return memo[(idx1,idx2)]
            
            elif dp[idx1][idx2-1]<dp[idx1-1][idx2]:
                memo[(idx1,idx2)]= solve(idx1-1,idx2) 
                return memo[(idx1,idx2)]
                
            else:
                one=solve(idx1-1,idx2)
                two=solve(idx1,idx2-1)
                memo[(idx1,idx2)]= one | two 
                return memo[(idx1,idx2)]
                
        return sorted(solve(m,n))