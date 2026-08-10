
from functools import lru_cache

class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        
        @lru_cache(None)

        def solve(idx1,idx2):
            if idx2==len(t):
                return 1 
            if idx1==len(s):
                return 0 
            take=0
            if s[idx1]==t[idx2]:
                take=solve(idx1+1,idx2+1)
            nottake=solve(idx1+1,idx2)

            return take+nottake
        return solve(0,0)

            

            
            