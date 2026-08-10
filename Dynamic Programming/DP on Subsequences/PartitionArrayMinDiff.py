

class Solution:
    def minimumDifference(self, nums: List[int]) -> int:

        n = len(nums)
        left = nums[:n//2]
        right = nums[n//2:]

        def subsets(arr):
            ans = [[] for i in range(len(arr) + 1)]

            def solve(idx, curr, cnt):
                if idx == len(arr):
                    ans[cnt].append(curr)
                    return

                solve(idx + 1, curr + arr[idx], cnt + 1)
                solve(idx + 1, curr, cnt)

            solve(0, 0, 0)
            return ans

        def binarysearch(arr, target):
            low = 0
            high = len(arr)

            while low < high:
                mid = (low + high) // 2

                if arr[mid] < target:
                    low = mid + 1
                else:
                    high = mid

            return low

        left_subsets = subsets(left)
        right_subsets = subsets(right)

        ans = float("inf")
        s = sum(nums)
        target = s // 2

        for i in range(len(left_subsets)):
            r = n//2 - i
            right_arr = right_subsets[r]

            right_arr.sort()

            for j in left_subsets[i]:

                need = target - j
                idx = binarysearch(right_arr, need)

                # Candidate at idx
                if idx < len(right_arr):
                    s1 = j + right_arr[idx]
                    s2 = s - s1
                    ans = min(ans, abs(s1 - s2))

                # Candidate just before idx
                if idx > 0:
                    s1 = j + right_arr[idx - 1]
                    s2 = s - s1
                    ans = min(ans, abs(s1 - s2))

        return ans