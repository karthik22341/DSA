
class Solution:
    def diameter(self, V, edges):
        # Code here
        graph={}
        for u,v in edges:
            if u not in graph:
                graph[u]=[]
            if v not in graph:
                graph[v]=[]
            graph[u].append(v)
            graph[v].append(u)
            
        self.length=0
        self.farnode=0
        def dfs(node,visited,l):
            visited.add(node) 
            if l>self.length:
                self.farnode=node
                self.length=l
            for nei in graph[node]:
                if nei not in visited:
                    dfs(nei,visited,l+1)
            
        dfs(0,set(),0)
        dfs(self.farnode,set(),0)
        return self.length
            
            