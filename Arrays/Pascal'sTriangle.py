
class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        n=numRows
        if n==1:
            return [[1]]
        if n==2:
            return [[1],[1,1]]
        out=[[1],[1,1]]
        for i in range(2,n):
            temp=[1]
            for j in range(len(out[-1])-1):
                temp.append(out[-1][j]+out[-1][j+1])
            temp.append(1)
            out.append(temp)
        return out
            