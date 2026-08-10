# Furthest Building You Can Reach leetcode

class Solution:
    def furthestBuilding(self, heights: List[int], bricks: int, ladders: int) -> int:

        cost=[]
        b=bricks
        l=ladders
        ans=-1
        for i in range(len(heights)):
            if i==len(heights)-1 or  heights[i]>=heights[i+1]:
                continue 

            diff=heights[i+1]-heights[i]
            heapq.heappush(cost,(diff))
            if ladders:
                ladders-=1 
                continue 
           
            if len(cost)>l:
                bricks-=heapq.heappop(cost) 
                if bricks<0:
                    return i 
        return len(heights)-1
                
           