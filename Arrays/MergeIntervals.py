

class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:

        intervals.sort()
        prevstart=intervals[0][0]
        prevend=intervals[0][1]
        ans=[[prevstart,prevend]]

        for i in range(1,len(intervals)):
            start=intervals[i][0]
            end=intervals[i][1]
            if start<=ans[-1][1]:
                ans[-1][1]=max(ans[-1][1],end)
                continue 
            ans.append([start,end])
            
        return ans 
            
            
            
