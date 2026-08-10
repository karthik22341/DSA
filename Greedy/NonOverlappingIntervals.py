#GFG 
import heapq
class Solution:
    def minRemoval(self, intervals):
        # code here
        heap=[]
        for x,y in intervals:
            heapq.heappush(heap,(y,x))
        
        prev_end=-1
        ans=0
        while heap:
            finish,st=heapq.heappop(heap) 
            if st>=prev_end:
                prev_end=finish
                continue 
            ans+=1
            
        return ans
        