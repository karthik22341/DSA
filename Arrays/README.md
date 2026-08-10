
-For a sorted array (possibly with duplicates) rotated by k positions:
The number of positions where arr[i] > arr[i+1] is at most 1.
It can be 0 or 1. if it is greater than 1,the array is not sorted.

- when loops runs until array last element ,always ensure that arr[i+1] is not written .use arr[(i+1) % n] instead of arr[i+1].
Reason:
% n wraps the index to 0, preventing out-of-bounds access and enabling circular array traversal.

-Find the first bad element, then use another pointer to bring good elements forward.use two pointers . (leetcode : move zeros to end) 

-The Dutch National Flag Algorithm is a 3-pointer technique used to sort an array containing only three distinct values (most commonly 0, 1, and 2) in one traversal (O(n)) and with extra space      O(1)

       Negative, Zero, Positive
       Small, Medium, Large
       Red, White, Blue
       Dutch National Flag is simply the 3-zone version of partitioning.

The array is divided into four regions
At any moment,

0 ........ low-1     -> All 0s

low ...... mid-1     -> All 1s

mid ...... high      -> Unknown elements

high+1 ... n-1       -> All 2s

def sortColors(nums):
    low = 0
    mid = 0
    high = len(nums) - 1

    while mid <= high:
        if nums[mid] == 0:
            nums[low], nums[mid] = nums[mid], nums[low]
            low += 1
            mid += 1

        elif nums[mid] == 1:
            mid += 1

        else:
            nums[mid], nums[high] = nums[high], nums[mid]
            high -= 1

    return nums

    **Moore's Voting Algorithm**
    -It is used to find a majority element (an element occurring more than n/2 times) in O(n) time and O(1) space by repeatedly cancelling out votes of different elements. Since the majority element appears more times than all other elements combined, it survives all cancellations and remains the final candidate.

    def majorityElement(nums):
    candidate = -1
    count = 0

    for num in nums:
        if count == 0:
            candidate = num

        if num == candidate:
            count += 1
        else:
            count -= 1

    return candidate

    - Whenever you  see 
       - Count no of subarrays with sum k 
       - maximum len of subarray with sum k 
       - minimum len of subarary with sum k 
       - Sum from index L to R 
    Always think of using prefix sum .

**Kadane's Algorithm:**

class Solution:
    def maxSubarraySum(self, arr):
        max_sum = float("-inf")
        temp = 0

        start = 0
        finalstart = 0
        finalend = 0

        for i in range(len(arr)):
            if temp == 0:
                start = i
            temp += arr[i]
            if temp > max_sum:
                max_sum = temp
                finalstart = start
                finalend = i
            if temp < 0:
                temp = 0

        print(arr[finalstart:finalend + 1])
        return max_sum

How to Recognize Kadane 
Look for these phrases:
✅ Maximum subarray sum
✅ Largest contiguous sum
✅ Best contiguous segment
✅ Maximum profit over a continuous period (can often be modeled this way)
✅ Maximum gain in a contiguous interval
✅ Minimum subarray sum	(Modified Kadane)
✅ Circular maximum subarray
If the question is simply asking:
"Find the contiguous subarray having the maximum sum."
Think Kadane immediately.
Do not use Kadane's Algorithm when the problem asks for an exact condition (e.g., sum = K, count of subarrays, sum divisible by K, equal 0s and 1s) or requires range queries.

----------------------------------------------------------------------------

**Maximum Sum Circular Subarray – Logic**

Observation 1: Two possible answers
The maximum sum subarray can be:

Normal (non-circular) → Found using Kadane's Algorithm.
Circular (wrap-around) → Starts near the end and continues from the beginning.
So the final answer is the maximum of these two cases.

Case 1: Normal Subarray
Use Kadane's Algorithm to find:

maxSubarraySum
Example:
[5, -3, 5]
Kadane = 7

Case 2: Circular Subarray

Instead of finding the wrapped subarray directly, think in reverse.
A circular subarray is the entire array except one contiguous subarray.

Example:

[5, -3, 5]

The circular answer is

5 + 5

which is equivalent to
Entire array
minus
[-3]

So,
Circular Sum = Total Sum − Minimum Subarray Sum
To maximize the remaining sum, we should remove the minimum-sum contiguous subarray.
Hence,
Circular Sum = Total Sum − MinKadane

Final Formula
Answer = max(
    Maximum Subarray Sum,
    Total Sum − Minimum Subarray Sum
)

Special Case: All Elements Negative
Example:
[-3, -2, -5]
Here,
Maximum Subarray = -2
Total Sum = -10
Minimum Subarray = -10
So, Total − Minimum = 0
This means removing the entire array, leaving an empty subarray, which is not allowed.
Therefore,
If maximumSubarray < 0:
    return maximumSubarray

-----------------------------------------------------------------------------------

Rotate a Matrix by 90°
1. Clockwise Rotation (90°)

Steps:
Transpose the matrix (swap mat[i][j] with mat[j][i]).
Reverse every row.

2. Anti-Clockwise Rotation (90°)

Steps:
Transpose the matrix.
Reverse every column.

**Prefix Sum + Hash Map (Subarray Sum = K)**:

Whenever a problem asks for subarrays with sum = k, think of Prefix Sum + Hash Map.
If prefixSum == k, then the subarray is from index 0 to the current index.
If (prefixSum - k) exists in the hash map, then the subarray is from the index immediately after an earlier occurrence of (prefixSum - k) to the current index.
Store the frequency of each prefix sum because the same prefix sum may occur multiple times, resulting in multiple valid subarrays.

 **Prefix Sum + Hash Map questions** :

1. Count Subarrays with Sum = K ⭐⭐⭐
2. Check if a Subarray with Sum = K Exists ⭐⭐⭐
3. Longest Subarray with Sum = K ⭐⭐⭐
4. Shortest Subarray with Sum = K
5. Count Subarrays with Sum Divisible by K ⭐⭐⭐
6. Longest Subarray with Equal 0s and 1s ⭐⭐⭐
7. Count Subarrays with Equal 0s and 1s
8. Longest Zero Sum Subarray ⭐⭐⭐
9. Count Zero Sum Subarrays
10. Continuous Subarray Sum (Multiple of K)
11. Binary Array Problems
12. Prefix XOR Pattern (Very Similar)