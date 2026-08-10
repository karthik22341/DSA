
# top and bottom represent row indices.
# left and right represent column indices.

# 1. Top row    →  top++
# 2. Right col  ↓  right--
# 3. Bottom row ←  bottom--
# 4. Left col   ↑  left++

# When are these if conditions useful?
# They prevent revisiting elements when:
# Only one row remains (if top <= bottom)
# Only one column remains (if left <= right)

class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        m = len(matrix)
        n = len(matrix[0])

        ans = []

        left = 0
        right = n - 1
        top = 0
        btm = m - 1

        while left <= right and top <= btm:

            for j in range(left, right + 1):
                ans.append(matrix[top][j])
            top += 1

            for i in range(top, btm + 1):
                ans.append(matrix[i][right])
            right -= 1

            if top <= btm:
                for j in range(right, left - 1, -1):
                    ans.append(matrix[btm][j])
                btm -= 1

            if left <= right:
                for i in range(btm, top - 1, -1):
                    ans.append(matrix[i][left])
                left += 1

        return ans