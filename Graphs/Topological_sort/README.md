
**Topological sort** :

-A Topological Sort is a linear ordering of vertices such that:
For every directed edge u → v, vertex u appears before vertex v in the ordering.
-Topological ordering is not always unique.
-Topological Sort exists only for DAG (Directed Acyclic Graph).

**Important Property:**
-If a graph has Cycle, Topological Sort does not exist.

**Main Idea of Kahn's Algorithm**:

-Calculate the indegree (number of incoming edges) for every node.
-Add all nodes with indegree = 0 to a queue (these have no prerequisites).
-Repeatedly remove a node from the queue, add it to the topological order, and reduce the indegree of its neighbors.
-If any neighbor's indegree becomes 0, add it to the queue.
Continue until the queue is empty.

Cycle Detection:

If all vertices are processed, the graph is a DAG (no cycle).
If some vertices remain unprocessed, the graph contains a cycle.

-if the input graph is valid, indegree should never become negative.
-Each indegree is decremented exactly as many times as it was incremented.


-**DFS Topological Sort**: Add nodes after recursion finishes , so reverse the answer at the end.
-**Kahn's Algorithm**: Add nodes when they are removed from the queue (their prerequisites are already satisfied), so do not reverse the answer.

