#leetcode
class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        idx=1
        n=len(nums)
        for i in range(1,n):
            if nums[i]!=nums[i-1]:
                nums[idx]=nums[i]
                idx+=1
        return idx
           

            

        