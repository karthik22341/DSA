

#  0-1 BFS

from typing import List
from collections import deque
from typing import List


class Solution:
    def minimumEdgeReversal(self,edges : List[List[int]], n : int, m : int, src : int, dst : int) -> int:
        # code here
        
        graph={}
        for u,v in edges:
            if u-1 not in graph:
                graph[u-1]=[]
            
            if v-1 not in graph:
                graph[v-1]=[]
          
            graph[u-1].append([v-1,0])
            graph[v-1].append([u-1,1])
            
        queue=deque()
        queue.append(src-1)
        
        dist=[float("inf")]*n
        dist[src-1]=0 
        
        while queue:
            node=queue.popleft()
            
            if node not in graph:
                graph[node]=[]
                
            for neighbour,weight in graph[node]:
                if dist[node]+weight<dist[neighbour]:
                    dist[neighbour]=dist[node]+weight 
                    if weight==0:
                        queue.appendleft(neighbour)
                    else:
                        queue.append(neighbour)
                  
                    
        if dist[dst-1]==float("inf"):
            return -1 
        else:
            return dist[dst-1]
            
            
            
            
            