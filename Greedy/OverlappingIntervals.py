#GFG Overlapping Intervals

class Solution:
    def mergeOverlap(self, arr):
        arr.sort()

        ans = [arr[0]]

        for st, end in arr[1:]:
            if st <= ans[-1][1]:
                ans[-1][1] = max(ans[-1][1], end)
            else:
                ans.append([st, end])

        return ans