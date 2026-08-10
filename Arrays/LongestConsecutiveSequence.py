# imp 
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        s=set(nums) 
        cnt=0 
        visited=set()
        ans=float("-inf")
        for i in  nums:
            if i in visited or i-1 in s:
                continue 
            cnt=1
            temp=i
            visited.add(temp)
            while temp+1 in s:
                cnt+=1 
                temp=temp+1 
                visited.add(temp)
            ans=max(ans,cnt)
          
        return ans 


        
                   
                  

        