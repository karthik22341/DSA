

from typing import List

class Solution:
    def kruskalsMST(self, V: int, edges: List[List[int]]) -> int:
        # code here
        n=V
        rank=[0]*n
        parent=[i for i in range(n)]
        
        def find(x):
            if x==parent[x]:
                return x 
            parent[x]=find(parent[x])
            return parent[x] 
        
        def union(x,y):
            pu=find(x) 
            pv=find(y) 
            
            if pu==pv:
                return 0
            
            if rank[pu]<rank[pv]:
                parent[pu]=pv 
            
            elif rank[pv]<rank[pu]:
                parent[pv]=pu
            
            else:
                parent[pv]=pu
                rank[pu]+=1 
            return 1
            
        min_cost=0 
        
        edges.sort(key=lambda x :x[2])
        
        for u,v,w in edges:
            if union(u,v):
                min_cost+=w 
        return min_cost
            
        
        
                
            
            
                
                
                
                
                
                
                
                
                
                
                
                
                
                
                
        