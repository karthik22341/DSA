

A problem is solvable by greedy when it has two properties:

Greedy choice property: A locally optimal choice (the best decision right now, without looking ahead) leads to a globally optimal solution. You never need to "reconsider" a choice once made.

Optimal substructure: The optimal solution to the whole problem contains optimal solutions to its subproblems.

The second property is shared with DP. The real differentiator is the first one — if you can prove that picking the best option at each step never hurts you, it's greedy. If picking the best option now can screw you over later (requiring you to compare multiple choices and their downstream effects), it's DP.

learn about lambda function and how to sort in descending order if tie comes then sort the second element by ascending order .