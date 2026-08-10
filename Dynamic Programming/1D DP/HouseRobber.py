#leetcode

class Solution:
    def rob(self, nums: List[int]) -> int:
        n=len(nums)
        dp=[-1]*(n)
        
        def solve(idx):
            if idx<0:
                return 0 

            if dp[idx]!=-1:
                return dp[idx]

            pick=nums[idx]+solve(idx-2)
            notpick=solve(idx-1)
            dp[idx]= max(pick,notpick)

            return dp[idx]

        solve(n-1)
        return dp[-1]





class Solution:
    def rob(self, nums: List[int]) -> int:
        n=len(nums)
        dp=[-1]*(n)
        if n<=1:
            return nums[0]
        dp[0]=nums[0]
        
        for idx in range(1,n):
            if idx>1:
                pick=nums[idx]+dp[idx-2]
            else:
                pick=nums[idx]
                
            notpick=dp[idx-1]
            dp[idx]= max(pick,notpick)

        return dp[-1]



