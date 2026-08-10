
import heapq
class Solution:
    def activitySelection(self, start, finish):
        #code here
        heap=[]
        
        for i in range(len(finish)):
            heapq.heappush(heap, (finish[i],start[i]))
            
        ans=0
        nextst=-1
        
        while heap:
            f,s=heapq.heappop(heap)
            
            if s>nextst:
                ans+=1 
                nextst=f 
        return ans
            
            
            
            
        
        