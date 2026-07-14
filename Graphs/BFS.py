
class Solution:
    def bfs(self, adj):
        # code here
        visited=set() 
        visited.add(0)
        
        queue=deque([0])
        ans=[]
        while queue:
            size=len(queue)
            temp=[]
            for i in range(size):
                ele=queue.popleft()
                temp.append(ele)
                
                for neighbour in adj[ele]:
                    if neighbour not in visited:
                        visited.add(neighbour)
                        queue.append(neighbour)
            ans.append(temp)
        
        return ans 
        