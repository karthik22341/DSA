
class Solution:
    def setMatrixZeroes(self, mat):
        # code here
        rows=set()
        cols=set()
        
        m=len(mat)
        n=len(mat[0])
        for i in range(m):
            for j in range(n):
                if mat[i][j]==0:
                    rows.add(i) 
                    cols.add(j)
        
        for i in range(m):
            for j in range(n):
                if i in rows or j in cols:
                    mat[i][j]=0 
        return mat 