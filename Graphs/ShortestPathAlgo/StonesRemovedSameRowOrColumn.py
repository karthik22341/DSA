
#offset should be greater than possible row index.
# Constraints:
# 1 <= stones.length <= 1000
# 0 <= xi, yi <= 104
# No two stones are at the same coordinate point.


class Solution:
    def removeStones(self, stones: List[List[int]]) -> int:
        
        parent={}
        offset=10001
        for x,y in stones:
            if x not in parent:
                parent[x]=x 
            if y+offset not in parent:
                parent[y+offset]=y+offset
        size={}
        for i in parent:
            size[i]=1 

        def find(x):
            if x==parent[x]:
                return x 
            parent[x]=find(parent[x])
            return parent[x] 
        
        def union(x,y):
            pu=find(x) 
            py=find(y) 

            if pu==py:
                return 
            
            if size[pu]<size[py]:
                parent[pu]=py 
                size[py]+=size[pu]
            else:
                parent[py]=pu 
                size[pu]+=size[py]

        for x,y in stones:
            union(x,y+offset) 
        for i in parent:
            find(i)
        s=set(parent.values())
        return len(stones)-len(s)
            

            



        