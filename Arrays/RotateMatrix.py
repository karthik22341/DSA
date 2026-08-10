
class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        temp=0
        n=len(matrix)
        for i in range(n):
            for j in range(n):
                if i>=j:
                    continue
                temp=matrix[j][i]
                matrix[j][i]=matrix[i][j]
                matrix[i][j]=temp
        for i in range(len(matrix)):
            matrix[i]=matrix[i][::-1]

        