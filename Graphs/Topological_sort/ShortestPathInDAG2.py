
# Shortest path in Directed Acyclic Graph using DFS.
# Coming to DFS ,first we find topo order and we process the topo order and do edge relaxation.
# Valid topo order exists only when given graph is DAG .


# It works  for both DFS and kanhs algo even, if the source vertex has a non-zero indegree.
# Because Kahn's algorithm guarantees:
# A node is dequeued only after all its predecessors have been dequeued.
# So even if the source has incoming edges, those predecessors are processed first.
# Since their distances are inf (they're unreachable from the source), they don't affect any shortest-path calculations.
# Only when the source itself is dequeued do meaningful relaxations begin.

from typing import List
class Solution:
    def shortestPath(self, V: int, E: int,edges: List[List[int]]) -> List[int]:
        graph={}
        for u,v,w in edges:
            if u not in graph:
                graph[u] = []
            graph[u].append([v,w])

        def topological(node):
            visited.add(node)
            if node not in graph:
                graph[node]=[]
            for neighbour,_ in graph[node]:
                if neighbour not in visited:
                    topological(neighbour)
            stack.append(node)
        visited=set()
        stack=[]
        for i in range(V):
            if i not in visited:
                topological(i)
        dist=[float('inf')]*V
        dist[0]=0
       
        while stack:
            node=stack.pop()
            if node not in graph:
                graph[node]=[]
            for neighbour,weight in graph[node]:
                if dist[node]+weight<dist[neighbour]:
                    dist[neighbour]=dist[node]+weight
        for i in range(len(dist)):
            if dist[i]==float('inf'):
                dist[i]=-1
        return dist
                    
                
            
            
       
        
                        
                         
                         
                         
                             
        