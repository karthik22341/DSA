#GFG  maximum sum of a subarray
class Solution:
    def maxSubarraySum(self, arr):
        max_sum = float("-inf")
        temp = 0

        start = 0
        finalstart = 0
        finalend = 0

        for i in range(len(arr)):
            temp += arr[i]

            if temp > max_sum:
                max_sum = temp
                finalstart = start
                finalend = i

            if temp < 0:
                temp = 0
                start=i+1

        print(arr[finalstart:finalend + 1])
        return max_sum
        
            
        