

class Solution:
    def isSubsetSum (self, arr, sum):
        dp=[[-1]*(sum+1) for i in range(len(arr))]
        def solve(idx,target):
            
            if target==sum:
                return True 
                
            if idx==len(arr):
                return False
            
            if dp[idx][target]!=-1:
                return dp[idx][target]
            
            one=False 
            two=False
            
            if target+arr[idx]<=sum:
                one=solve(idx+1,target+arr[idx])
            
            two=solve(idx+1,target)
        
            dp[idx][target]=one or two
            return dp[idx][target]

        return solve(0,0)
            
        


    class Solution:
    def isSubsetSum (self, arr, sum):
        # code here \
        n=len(arr)
        
     
        dp=[[-1]*(sum+1) for i in range(n+1)]
        
        for i in range(len(arr)+1):
            dp[i][sum]=1
        
        for i in range(sum+1):
            dp[n][i]=0
        
        dp[n][sum]=1
            
        for idx in range(n-1,-1,-1):
            for target in range(sum,-1,-1):
            
                one=False 
                two=False
                
                if target+arr[idx]<=sum:
                    one=dp[idx+1][target+arr[idx]]
                
                two=dp[idx+1][target]
            
                dp[idx][target]=one or two
                
        return dp[0][0]


            
        
        
        
        
        