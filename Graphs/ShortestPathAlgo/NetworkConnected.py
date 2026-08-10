

class Solution:
    def makeConnected(self, n: int, connections: List[List[int]]) -> int:

        size=[1]*n 
        parent=[i for i in  range(n)]
        self.cables=0

        def find(x):
            if x==parent[x]:
                return x 
            parent[x]=find(parent[x])
            return parent[x]

        def union(x,y):
            pu=find(x)
            pv=find(y) 
            if pu==pv:
                self.cables+=1 
                return 
            if size[pu]<size[pv]:
                parent[pu]=pv
                size[pv]+=size[pu]
            else:
                parent[pv]=pu 
                size[pu]+=size[pv] 
            return 
        for u,v in connections:
            union(u,v)

        for i in range(n):
            find(i)
        sets=set(parent)
       
        if len(sets)==1:
            return 0
        if self.cables>=(len(sets)-1):
            return len(sets)-1
        return -1

            
            
           

        