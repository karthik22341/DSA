

class Solution:
    def maxLen(self, arr):
        # code here
        for i in range(len(arr)):
            if arr[i]==0:
                arr[i]=-1 
        
        d={}
        ps=0 
        ans=0 
        
        for i in range(len(arr)):
            ps+=arr[i]
            if ps==0:
                ans=i+1 
            if ps in d:
                ans=max(ans,i-d[ps])
            
            if ps not in d:
                d[ps]=i 
        return ans 