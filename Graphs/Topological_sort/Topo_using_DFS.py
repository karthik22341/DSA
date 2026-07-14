
class Solution:
    def topoSort(self, V, edges):
        graph={}
        for u,v in edges:
            if u not in graph:
                graph[u]=[]
            graph[u].append(v)
        
        stack=[]
        visited=set()
        
        def dfs(node):
            visited.add(node) 
            
            if node not in graph:
                graph[node]=[]
            for neighbour in graph[node]:
                if neighbour not in visited:
                    dfs(neighbour) 
            stack.append(node) 
        
        for i in range(V) :
            if i not in visited:
                dfs(i)
        print(stack[::-1])    
        return stack[::-1]
                

     # if current node has no out going edges or all neighbours of current node are already
     #  visited , then the for loop won't execute ,so we have append elements into stack outside
     #  for loop not inside for loop next after dfs() call  .
        