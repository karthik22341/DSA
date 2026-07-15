
-[Problem](https://www.geeksforgeeks.org/problems/course-schedule-i/1)

class Solution:
    def canFinish(self, n, prerequisites):
        # code here 
        indegree=[0]*n 
        adj={}
        for v,u in prerequisites:
            if u not in adj:
                adj[u]=[]
            indegree[v]+=1
            adj[u].append(v) 
            
        queue=deque()
        for i in range(n):
            if indegree[i]==0:
                queue.append(i) 
        ans=[]
        while queue:
            node=queue.popleft() 
            ans.append(node)
            if node not in adj:
                adj[node]=[]
            for neighbour in adj[node]:
                indegree[neighbour]-=1 
                if indegree[neighbour]==0:
                    queue.append(neighbour) 
            
      
        return len(ans)==n
        