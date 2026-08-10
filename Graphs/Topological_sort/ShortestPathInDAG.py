#Shortest path in Directed Acyclic Graph using TOPO (GFG)

from typing import List
from collections import deque

class Solution:
    def shortestPath(self, V: int, E: int,
                     edges: List[List[int]]) -> List[int]:
                         
                        graph={}
                        indegree=[0]*V
                        for u,v,w in edges:
                            if u not in graph:
                                graph[u]=[]
                            graph[u].append([v,w])
                            indegree[v]+=1 

                        queue=deque()
                        for i in range(V):
                            if indegree[i]==0:
                                queue.append((i))

                        ans=[float("inf")]*V
                        ans[0]=0

                        while queue:
                            node=queue.popleft() 
                        
                            if node not in graph:
                                graph[node]=[]
                            for neighbour,w in graph[node]:
                                if ans[node]+w<ans[neighbour]:
                                    ans[neighbour]=ans[node]+w
                                indegree[neighbour]-=1 
                                if indegree[neighbour]==0:
                                    queue.append(neighbour)
                                    
                        for i in range(len(ans)):
                            if ans[i]==float("inf"):
                                ans[i]=-1
                            
                        return ans
                            
                        
        

