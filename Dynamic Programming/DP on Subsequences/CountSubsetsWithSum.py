

class Solution:
    def perfectSum(self, arr, target):
        n = len(arr)
        s = sum(arr)
        dp = [[-1] * (s + 1) for _ in range(n + 1)]

        def solve(idx, s):

            if s > target:
                return 0

            if idx == len(arr):
                if s == target:
                    return 1
                return 0

            if dp[idx][s] != -1:
                return dp[idx][s]

            take = solve(idx + 1, s + arr[idx])
            nottake = solve(idx + 1, s)

            dp[idx][s] = take + nottake
            return dp[idx][s]

        return solve(0, 0)
    







    class Solution:
    def perfectSum(self, arr, target):
        n = len(arr)
        summ = sum(arr)

        dp = [[0] * (summ + 1) for _ in range(n + 1)]
        dp[n][target] = 1

        for idx in range(n - 1, -1, -1):
            for s in range(summ, -1, -1):

                take = 0

                if s + arr[idx] <= target:
                    take = dp[idx + 1][s + arr[idx]]

                nottake = dp[idx + 1][s]

                dp[idx][s] = take + nottake

        return dp[0][0]