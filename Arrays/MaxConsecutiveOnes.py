
#MaxConsecutiveOnes(leetcode)

class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        cnt=0
        a=0
        for i in range(len(nums)):

            if nums[i]!=0:
                cnt+=1
            else:
                if cnt>a:
                    a=cnt
                cnt=0
        return max(a,cnt)

        