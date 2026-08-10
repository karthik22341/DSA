


class Solution:
    def countPartitions(self, arr, diff):
        # code here
        
        dp=[[-1]*(sum(arr)+1) for i in range(len(arr)+1)]
        
        
        def solve(idx,s1):
            
            if idx==len(arr):
                if s1-(sum(arr)-s1)==diff:
                    return 1 
                return 0 
                
            if dp[idx][s1]!=-1:
                return dp[idx][s1]
            
            take=solve(idx+1,s1+arr[idx])
            nottake=solve(idx+1,s1) 
            
            dp[idx][s1]= take+nottake 
            return dp[idx][s1]
            
        return solve(0,0)



class Solution:
    def countPartitions(self, arr, diff):
        # code here
        s=sum(arr) 
        n=len(arr)
        
        dp=[[0]*(s+1) for i in range(n+1)]
        
        for s1 in range(s+1):
            if s1-(s-s1)==diff:
                dp[n][s1]=1
        

        for idx in range(n-1,-1,-1):
            for s1 in range(s+1):
                
                take=0 
                
                if s1+arr[idx]<=s:
                    take=dp[idx+1][s1+arr[idx]]
                nottake=dp[idx+1][s1] 
                
                dp[idx][s1]= take+nottake 
        
        return dp[0][0]

            

