class Solution:
    def findMinArrowShots(self, points: List[List[int]]) -> int:
        points.sort() 
        end=float("inf")
        ans=1
        for x1,x2 in points:
            if x1<=end:
                end=min(end,x2)
            else:
                ans+=1 
                end=x2
        return ans
            






       