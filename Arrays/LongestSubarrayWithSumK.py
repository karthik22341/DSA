#GFG Longest Subarray with sum k 

class Solution:
    def longestSubarray(self, arr, k):  
        # code here
        d={}
        max_len=0
        temp=0 
        for i in range(len(arr)):
            temp+=arr[i]
            
            if temp==k:
                max_len=i+1 
                
            if temp-k in d :
                max_len=max(max_len,i-d[temp-k])
            
            if temp not in d:
                d[temp]=i 
        return max_len
       
            
        
        
            
        
                
            
    