

from typing import List
class Solution:
    def numOfIslands(self, rows: int, cols : int, operators : List[List[int]]) -> List[int]:
        # code here
    
        matrix=[]
        for i in range(rows):
            matrix.append([0]*cols)
            
        size={}
        parent={}
        
        for i in operators:
            parent[tuple(i)]=tuple(i) 
            size[tuple(i)]=1
       
        
        def find(x):
            if x==parent[x]:
                return x 
            parent[x]=find(parent[x])
            return parent[x]
            
        def union(x,y):
            rx=find(x)
            ry=find(y)
            
            if rx==ry:
                return False 
            if size[rx]<=size[ry]:
                parent[rx]=ry 
                size[ry]+=size[rx]
            else:
                parent[ry]=rx
                size[rx]+=size[ry] 
            return True 
                
        
        
        dr=[[0,1],[0,-1],[1,0],[-1,0]]
        ans=[]
        cnt=0
        visited=set()
        for row,col in operators:
            if (row,col) in visited:
                ans.append(cnt)
                continue 
            visited.add((row,col))
            matrix[row][col]=1
            cnt+=1
            for dx,dy in dr:
                nrow=dx+row 
                ncol=dy+col
                if 0<=nrow<rows and 0<=ncol<cols and matrix[nrow][ncol]:
                    if union((row,col),(nrow,ncol)):
                        cnt-=1 
            ans.append(cnt)
        return ans
                    
                    
                    
        
   
                
        
        
           
                
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        