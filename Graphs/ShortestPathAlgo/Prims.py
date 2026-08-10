

import heapq 
class Solution:
    def spanningTree(self, V, edges):
        # code here
        graph={}
        for u,v,w in edges:
            if u not in graph:
                graph[u]=[]
            if v not in graph:
                graph[v]=[]
            graph[u].append([v,w])
            graph[v].append([u,w])
        
        heap=[]
        heapq.heappush(heap,(0,0,-1))
        
        path=[]
        cost=0
        visited=set()
     
        
        while heap:
            weight,node,parent=heapq.heappop(heap)
            if node in visited:
                continue
           
            visited.add(node) 
            cost+=weight 
            if parent!=-1:
                path.append([parent,node])
            if node not in graph:
                graph[node]=[]
            for nei,wt in graph[node]:
                if nei not in visited:
                    heapq.heappush(heap,(wt,nei,node))
                    
        print(path)
        return cost
                
                
                
                
                
                
                
                
                
                
                
                
                
                
        
        