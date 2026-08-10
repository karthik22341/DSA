
#we can also sort the array and use 2 pointer technique 

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d={}
        for i in range(len(nums)):
            if( target - nums[i]) in d:
                return [d[target - nums[i]],i]
            d[nums[i]]=i

       
        