
In the lower bound problem, if every element is smaller than the target, the correct answer is len(arr), which represents the insertion position after the last element. Therefore, the search space is [0, len(arr)], so we initialize:

low = 0
high = len(arr)

-low and high define the search space, and the search space is determined by the possible answers—not by the array itself.

Rule to remember
low = mid + 1 / high = mid - 1 → while low <= high ✅ (because mid is eliminated)
low = mid / high = mid → while low < high ✅ (because mid is retained in the search space, so the loop condition must prevent infinite repetition)
The search space must strictly shrink in every iteration.


Classical binary search (exact search):
while low <= high
low = mid + 1, high = mid - 1
Last remaining candidate must be checked.

Boundary search (lower bound / upper bound):
while low < high
high = mid, low = mid + 1 
The loop narrows the range until only one candidate remains, and that candidate is the answer.