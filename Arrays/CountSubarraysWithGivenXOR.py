

class Solution:
    def subarrayXor(self, arr, m):
        # code here
        d={}
        xor=0 
        ans=0
        for i in arr:
            xor^=i 
            
            if xor==k:
                ans+=1 
            
            if xor^k in d:
                ans+=d[xor^k]
            
            if xor in d:
                d[xor]+=1 
            else:
                d[xor]=1 
        return ans 
                
        