

class Solution:
    def findMotherVertex(self, V, edges):
        # code here
        
        adj={}
        
        for u,v in edges:
            if u not in adj:
                adj[u]=[]

            adj[u].append(v)

        
        def solve(node):
            visited.add(node)
            
            if node not in adj:
                adj[node]=[]
            for nei in adj[node]:
                if nei not in visited:
                    solve(nei)
            
        
        visited=set()
        candidate=-1
        for vertex in range(V):
            if vertex not in visited:
                solve(vertex)
                candidate=vertex 
        visited=set() 
        solve(candidate)
        if len(visited)==V:
            return candidate
        return -1 
                
        
        