
#very very imp , leetcode maximum-sum-circular-subarray
# logic is written in README file 

class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:

        def maxSumSubarray(A):
            maxsum=float("-inf")
            temp=0 
            for  i in A:
                temp+=i 
                maxsum=max(maxsum,temp) 
                if temp<0:
                    temp=0 
            return maxsum
        def smallestSumSubarray(A):
            minsum=float("inf")
            temp=0 
            for i in range(len(A)):
                temp+=A[i] 
                if temp<minsum:
                    minsum=temp 
                if temp>0:
                    temp=0 
            return minsum

        ans1=maxSumSubarray(nums)
        if ans1<0:
            return ans1 
        ans2=smallestSumSubarray(nums)

        return max(ans1,(sum(nums)-ans2))
   
            



            


            
                




        