

# Same code as Longest Common Subsequence 

class Solution:
    def longestPalindromeSubseq(self, s: str) -> int:

        s1=s
        s2=s[::-1]

        dp=[[0]*(len(s1)+1) for i in range(len(s1)+1)]

        for idx1 in range(1,len(s1)+1):
            for idx2 in range(1,len(s1)+1):
                if s1[idx1-1]==s2[idx2-1]:
                    dp[idx1][idx2]=1+dp[idx1-1][idx2-1]
                    continue 
                dp[idx1][idx2]=max(dp[idx1-1][idx2],dp[idx1][idx2-1])
        return dp[-1][-1]
    





# Another approach 
class Solution:
    def longestPalindromeSubseq(self, s: str) -> int:

        n = len(s)
        dp = [[-1] * n for _ in range(n)]

        def f(low, high):

            if low > high:
                return 0 
            if low == high:
                return 1
            if dp[low][high] != -1:
                return dp[low][high]

            if s[low] == s[high]:
                dp[low][high] = 2 + f(low + 1, high - 1)
            else:
                dp[low][high] = max(f(low, high - 1),f(low + 1, high))

            return dp[low][high]

        return f(0, n - 1)

        