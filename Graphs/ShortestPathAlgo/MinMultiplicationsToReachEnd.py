

# Minimum Multiplications to reach End


from collections import deque
class Solution:
    def minSteps(self, arr, start, end):
        # code here
        
        queue=deque()
        queue.append((start,0))
        visited=[0]*1000
        visited[start]=1
        if start==end:
            return 0
        while queue:
            num,operations=queue.popleft() 
            
            for i in arr:
                new_num=(num*i)%1000
                if new_num==end:
                    return operations+1
                if visited[new_num]==0:
                    visited[new_num]=1
                    queue.append((new_num,operations+1))
        return -1
          
        
        
       