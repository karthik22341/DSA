

class Solution:
    def cntSubarrays(self, arr, k):
        # code here
        d={}
        prefixsum=0 
        ans=0
        
        for i in range(len(arr)):
            prefixsum+=arr[i]
            if prefixsum==k:
                ans+=1 
            
            if prefixsum-k in d:
                ans+=d[prefixsum-k]
            
            if prefixsum in d:
                d[prefixsum]+=1 
            else:
                d[prefixsum]=1
        return ans
                