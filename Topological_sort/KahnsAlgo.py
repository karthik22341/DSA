

# Kahn's Algorithm (Topological Sort using BFS).
# 
from collections import deque
class Solution:
    def topoSort(self, V, edges):
        # Code here
        graph={}
        indegree=[0]*V
        
        for u,v in edges:
            if u not in graph:
                graph[u]=[]
            graph[u].append(v)
            indegree[v]+=1
            
        queue=deque()
        ans=[]
        for i in range(V):
            if indegree[i]==0:
                queue.append(i)
              
                
        
        
        while queue:
            node=queue.popleft()
            ans.append(node)
            if node not in graph:
                graph[node]=[]
            for neighbour in graph[node]:
                indegree[neighbour]-=1
                if indegree[neighbour]==0:
                    queue.append(neighbour)
        return ans
        
        
        
       