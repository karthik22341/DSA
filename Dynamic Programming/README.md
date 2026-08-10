
Dynamic Programming is not a separate algorithm. It is an optimization technique.
It optimizes recursion by avoiding repeated calculations.

**What is Dynamic Programming?**

Definition:
Dynamic Programming is a technique used to solve problems by:
Breaking a problem into smaller subproblems.
Solving each subproblem only once.
Storing (memoizing) the answer.
Reusing the stored answer whenever needed.

Instead of solving the same problem repeatedly, DP saves the result and reuses it.


**Two Conditions for DP**
A problem should have both of these properties.

1. Overlapping Subproblems:
Overlapping subproblems means the same subproblem appears again and again during the computation.

2. Optimal Substructure:
The optimal solution can be built using optimal solutions of smaller subproblems.

If a recursive problem divides into unique, non-overlapping parts (like Merge Sort), dynamic programming is useless.You need both optimal substructure (building blocks) and overlapping subproblems for it to work.

**Three Ways to Solve DP**

1. Pure Recursion
2. Memoization (Top-Down Approach)
3. Tabulation (Bottom-Up Approach)


1. **Memoization (Top-Down DP)**:

Memoization is a DP technique in which we solve the problem recursively and store the result of each solved subproblem. Whenever the same subproblem is encountered again, we return the stored result instead of recomputing it.

Memoization = Recursion + Memory

Why is it called Top-Down?
We start from the main problem and keep breaking it into smaller problems until we reach the base case.
We are moving from the top (main problem) to the bottom (base case).
Hence, Top → Down

2. **Tabulation (Bottom-Up DP)**:
 
 Tabulation solves problems from the smallest subproblem to the original problem without using recursion.(Base case ---> Main answer)

 Why is it called Bottom-Up?
Instead of starting from the main problem,
we start from the smallest problem.

# **STEPS TO CONVERT RECURSION TO MEMOIZATION**:

Step 1: Write the Recursive Function
Step 2: Find the changing Parameters (state parameters).
   Which parameters can have different values in different recursive calls and define a different subproblem?
   Those are the changing parameters.
  Ignore parameters that never change (like the input array, string, etc.)

Step 3: Decide the DP Dimensions:
Number of state parameters = Number of DP dimensions

State Parameters	DP Array
 (n)             	dp[] (1D)
(i, j)	          dp[][] (2D)
(i, j, k)	        dp[][][] (3D)


Step 4: Decide the Size:
Possible values of each state parameter = Size of that dimension
Example 1: Fibonacci
fib(n)

State parameter: n 
Possible values: 0, 1, 2, ..., n
Total values: n + 1
DP: dp = [-1] * (n + 1)

Step 5: Check Whether the Subproblem is Already Solved. if yes then return the stored value.
Step 6: Solve the Current Subproblem and store its result 
step 7: Return the stored result.

# **STEPS TO CONVERT RECURSION TO TABULATION**:

Step 1: Write the Recursive Solution.
Step 2: Declare the DP array .
Step 3: Initialize the Base Cases
Step 4: Fill the DP Array in the Correct Order
Traverse the DP array in an order such that all the states required to compute the current state have already been computed.

Step 5: Replace Recursive Calls with DP Values
Step 6: Return the Final Answer


This is the standard progression for DP problems:
Recursion → Memoization → Tabulation → Space Optimization.

In DP, we usually don't use global variables. We make the recursive function return the answer.

try to represent the problem in terms of index 
do all possible stuffs according to the problem statement 
if they ask for , sum of all stufffs just count all ways and  min of all stuffs just  find min 

**STEPS TO SOLVE ANY DP PROBLEM**:

Rule 1: Represent the problem as a state (usually an index)
Ask: "What information uniquely describes where I am in the problem?"

Rule 2: From the current state, try all valid choices

Rule 3: Combine the answers according to the question
Minimum answer → min(...)
Maximum answer → max(...)
Number of ways → +
Boolean answer → or (or and, depending on the problem)


"When can I answer the question immediately without making any more recursive calls?"
That is your base case.


In most DP problems, we do NOT pass an accumulated cost/value as a parameter. Instead, the recursive function itself returns the optimal value (min/max/count).



**Converting Recursion to Memoization:**
Array vs Dictionary
✅ Use an Array (List) when:
You know the range of every state variable.
The total number of states is manageable.

✅ Use a Dictionary when:
You don't know the range of one or more state variables.
The state space is sparse.
The total number of possible states is too large for an array.



My rule for every DP problem:

Write the recursive function.
solve(state1, state2, state3)

Write the memoization lookup.
dp[state1][state2][state3]

Declare the array in the same order.
dp = [[[... for state3] for state2] for state1]
           
A DP state should contain only the minimum information needed to uniquely identify a subproblem (such as index, remaining capacity, mask, previous state, etc.). The answer should normally be returned by the recursive function, not carried as a parameter.


**Memory limit Exceeded constraints:**
unique states limits for dict and list

The Dict Limit: If you are using a Python dictionary {}, your maximum number of unique states should stay under 1 to 2 million.

The Array Limit: If you are using a 2D or 3D list (e.g., [[0]*N for _ in range(M)]), you can store up to ~30 million integers safely.



**Meet in the Middle**:

Meet in the Middle (MITM) is an algorithmic technique used to solve problems where we need to explore a very large number of subsets or combinations.

The main idea is:
Split the input into two halves, solve each half separately, and then combine the results efficiently.

Suppose we have N = 40 elements.

Every element has two choices: either take it or not take it .Therefore, total subsets are:
2^40 ≈ 1 trillion

Checking all of them is too expensive.Using Meet in the Middle

Split 40 elements into:
Left  → 20 elements
Right → 20 elements

Now:
2^20 ≈ 1 million
So instead of handling 1 trillion combinations directly, we handle roughly 1 million possibilities per half.
That is the main advantage of Meet in the Middle.

# VERY IMPORTANT PATTERN 
In many DP problems, the question does not ask only for the optimal value.
For example, it may ask:

Print one LCS. (Longest Common Subsequence)
Print all LCSs.
Find the lexicographically smallest LCS.
Find the lexicographically smallest indices of an LCS.
Return the actual sequence/path/choices that produce the optimal value.

For these problems, the general approach is:
First build the DP table that tells us the optimal value for every state. Then use that DP table to reconstruct the actual answer.

EXAMPLE : 

When a DP problem asks for all longest common subsequences, we should separate the problem into two phases.
Phase 1: Build the DP table
First solve the normal LCS length problem using tabulation.

Phase 2: Use the DP table to find all LCSs
The DP table only tells us the length. It does not directly contain all the LCS strings.
So we use the DP table to reconstruct the answers.

Before writing tabulation code, first think: “Should I use forward tabulation or backward tabulation for this problem?”

Some problems, especially those requiring lexicographically smallest indices/answers, may be easier to formulate with a forward-looking DP so that reconstruction can be performed from left to right.