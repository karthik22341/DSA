

import heapq
from collections import deque
import heapq
class Solution:
    def minMeetingRooms(self, start, end):
        
        intervals=list(zip(start,end))
        intervals.sort() 
        
        heap=[]
        ans=float("-inf")
        for s,e in intervals:
            
            while heap and heap[0]<=s:
                heapq.heappop(heap)
            
            heapq.heappush(heap,e)
            ans=max(ans,len(heap))
        return ans 
            
                
           
                
                
            
            
            
        
        
        
        
            
            
            
            
            
        
        
        
        
