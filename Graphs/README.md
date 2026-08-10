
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

-DFS topological sort does not automatically detect cycles.
-It only pushes vertices after exploring neighbors.
-So DFS alone does not guarantee a valid topological order on graphs with cycles.if the given graph is a DAG then only you can use it else it gives topological order containing all nodes but invalid because , DFS only checks whether a node was visited.

Kanhs Algorithm :
Rule 1: Nodes that are part of a cycle never appear in Kahn's algorithm.
0 → 1 → 2
    ↑   ↓
    └───┘
output : 0

Rule 2: Nodes that are not in a cycle may or may not appear.
Case A: Not in a cycle and not blocked ✅
  0 → 1 → 2

  3 → 4
  output : 0 3 1 4 2  All nodes appear. 

  Case B: Not in a cycle but blocked by a cycle ❌  

  0 → 1 → 2
    ↑   ↓
    └───┘
         |
         v
         3

output: 0 
-Node 3 is not in the cycle, but it still doesn't appear because it depends on a cyclic node.
-A node is added only when its indegree becomes 0.
-For the cycle,every node always has indegree at least 1.
-Nobody becomes zero.So they are never processed.


**Shortest Path in DAG** :
There are two independent tasks:
-when you want shortest distance from node 0(src),you have to insert all nodes with indegree 0 into deque not only src vertex. 
-For the Shortest Path in a DAG, Topological Sort is not solving the shortest path problem itself. It is simply acting as a special traversal order.
-Kahn's algorithm → Needs all indegree-0 nodes to generate a valid topological order.
-Shortest path relaxation → Starts only from source 0 because only ans[0] = 0 all the rest are set to infinity. 


-Topological order does not guarantee that the node you pop has the minimum distance from the source, even if all edge weights are 1.
-It only guarantees that all predecessors of that node have already been processed.



Pattern 1 (Self-management)
def dfs(node):
    visited.add(node)

    ...
    dfs(child)
    ...

    visited.remove(node)

Each recursive call is responsible for its own state.

Pattern 2 (Parent-management)
dfs(parent):
.....
.....
for  loop :
      visited.add(child)
      dfs(child)
      visited.remove(child)


Now the parent is responsible.
dfs(A)
"I will mark B."
     dfs(B):
     ...

"I will unmark B."
Notice that B itself never marks or unmarks itself.

Do they both  produce the same traversal?
Yes.

Pattern 1: Each recursive call manages its own state. → Recommended for almost all backtracking problems.
Pattern 2: The parent manages the child's state. → Works in many cases (including graph DFS), but is less general and more prone to mistakes.

So while both can often produce the same result, Pattern 1 is the pattern you should build into your habit, because it extends naturally to virtually every backtracking problem you'll encounter.


if node not in graph:
    graph[node] = []
write this code for both directed and undirected graphs .

**Shortest Path Algorithms** :

In Dijkstra's algorithm, during edge relaxation, a node may first receive a larger  distance because its current distance is initially ∞.

Later, while exploring another path, we may discover a shorter distance to the same node. In that case:

We update the node's distance.
We push this new (shorter_distance, node) into the min-heap.
The old (larger_distance, node) entry remains in the heap but becomes stale.

Since the heap is a min-heap, the entry with the shorter distance is always popped before the stale larger-distance entry.

When the node is popped for the first valid time, its distance is guaranteed to be the shortest possible and is therefore finalized.

Later, when the stale larger-distance entry is popped, it is ignored because:

if dist > distance[node]:
    continue

Important Observation
During edge relaxation, a node's distance can only decrease, never increase.
If the current shortest known distance is d, then relaxation can only:
leave it unchanged, or replace it with a smaller value.It will never update it to a larger value.


-Dijkstra works if and only if every edge weight is non-negative (0 or positive).
Dijkstra relies on this property:
Once a node is removed (popped) from the min-heap, its shortest distance is final and will never improve.
Negative edges break this assumption because a path discovered later can reduce the distance to an already finalized node.

-when ever you are travelling in a matrix from a source to destination ,check first is source or destination cell is valid or invalid.


If you're implementing Dijkstra in the standard way (with a priority queue), you almost always need a distance/best-cost array or matrix.
However, there are a few situations where you don't.
1. If you only want the shortest distance to one destination (using a visited/finalized array)
2. If the graph is a tree.In a tree,Exactly one path exists between any two nodes.
3. If edge weights are all equal,here bfs gives answer.



**Min Heap (heapq) Rule**:

A min heap always removes (heappop) the tuple with the smallest first element. Therefore, always push the priority value first.

If the priority is distance, push (distance, node).
If the priority is cost, push (cost, node).
If the priority is time, push (time, node).
If the priority is stops, push (stops, node,distance).(leetcode 787)


Important:
If the first elements are equal, Python compares the second elements. If those are also equal, it compares the third elements, and so on (lexicographical comparison).


-If every move increases the cost by the same constant amount, a normal queue (BFS) is sufficient because nodes are naturally processed in increasing cost order. A priority queue is needed only when different moves can increase the cost by different amounts.

Rule of Thumb
✅ Constant increase (same cost/weight for every edge) → Use a normal Queue (BFS).
✅ Variable increase (different weights/costs) → Use a Min Heap (Priority Queue / Dijkstra).

Rule 1: Put the most important priority first in minheap
Ask yourself:
"What quantity must always be minimum when I process a state/node?"
That quantity goes first in the min heap in dijsktras.



**0-1 BFS Explained**

-0-1 BFS is a shortest path algorithm used for graphs where every edge weight is either 0 or 1.
- if the edge weight is 0 ,then it is pushed to left side of deque else it pushed to the right side .
-It is essentially an optimized version of Dijkstra for this special case.
The deque always tries to keep vertices in increasing order of their distance from the source.
Examples:
     Minimum edge reversals ( Minimum Edge Reversal teaches us that the original graph is not always the graph you solve on.we  have to modify it sometimes )


**Bellman-Ford**:

-Bellman-Ford finds the shortest distance from a source vertex to every other vertex in a weighted graph.
-For an undirected graph, you represent every edge as two directed edges.

Unlike Dijkstra, it can handle:
✅ Positive edge weights
✅ Zero edge weights
✅ Negative edge weights
✅ Detect negative weight cycles

When to use Bellman-Ford

-The graph contains negative edge weights.
-You need to detect negative weight cycles.
-The problem explicitly mentions negative costs, credits, or rebates.
-Constraints are small enough that O(VE) is acceptable.

When not to use Bellman-Ford

-All edge weights are non-negative. Prefer Dijkstra because it is much faster.
-All edges have the same weight. Use BFS.
-Edge weights are only 0 and 1. Use 0-1 BFS.
-The graph is a DAG. Use Topological Sort + Relaxation, which runs in O(V+E).

- Bellman-Ford doesn't require an adjacency list. Instead, it works directly on an edge list in the format (u, v, weight). It relaxes every edge sequentially for V - 1 iterations, where V is the number of vertices to compute the shortest distances from the source.

A cycle is called a negative cycle if the sum of its edge weights is negative. Because the total weight of one lap is negative, every additional lap reduces the total path cost.( if the total edge weight is positive in first lap then it never decreases on further laps)


A negative cycle does not always make all shortest paths undefined. If the negative cycle is reachable from the source, then no finite shortest path exists for any vertex that is reachable from that cycle, because the path cost can be reduced indefinitely by traversing the cycle repeatedly. Vertices that are not affected by the cycle still have well-defined shortest paths.

In bellman algo, during edge relaxation always first check is current node reachable or not (i.e if u!=10**8 and dist[u]+weight < dist[v]) because if weight is negative then the answer may wrong and integer overflow may  occur in other langs


-A Minimum Spanning Tree (MST) is a spanning tree of a connected, undirected, weighted graph that connects all vertices with no cycles and has the minimum possible total edge weight. An MST always contains exactly V−1 edges.we can reach every vertex from every other vertex.
-There may be many spanning trees, but the MST is the one with the smallest total cost. Kruskal's and Prim's are the two standard greedy algorithms used to construct an MST.

 -A cyclic graph can absolutely have an MST. In fact, most MST problems are given on graphs that contain cycles.

The important distinction is:
The original graph can contain cycles.
The MST itself must not contain any cycles.

Prims algorithm:
The min-heap always pops the minimum-weight edge that connects the current MST to an unvisited (new) vertex.

**Disjoint Sets (also called Union-Find or Disjoint Set Union (DSU))**:

Disjoint means having no common elements.

ex: 
Set A = {1, 2, 3}
Set B = {4, 5}
Set C = {6, 7, 8}
These are disjoint sets because no element appears in more than one set.


Disjoint Set Union  is used to efficiently maintain a collection of disjoint (non-overlapping) sets. It supports:
-It is used to  determine whether two vertices belong to the same connected component or different components at any point in time.

There are only two main operations.
1.Find
find(x),Returns the ultimate parent (leader/root) of the set containing x.

2. Union
union(x, y),Merge the two sets containing x and y.

Consider an edge (u, v).
-Find the ultimate (root) parent of u and v, say pu and pv.
-If pu == pv, both vertices are already in the same set, so no union is needed (and in Kruskal's algorithm, this edge would create a cycle).
-Otherwise, compare the ranks of pu and pv.
-If rank[pu] < rank[pv], make pv the parent of pu.
-If rank[pu] > rank[pv], make pu the parent of pv.
-If rank[pu] == rank[pv], make either one the parent of the other and increase the rank of the new parent by 1.

we do Path Compression,Whenever we search for the root,make every node directly point to it.
path compression only happens when we call find function.

Before:
1
|
2
|
3
|
4

Call ,find(4)

After compression:

    1
  / | \
 2  3  4

Everything points directly to the root.

Where is DSU Used?

1. Kruskal's Algorithm

2. Cycle Detection in Undirected Graphs

For each edge:
(u, v)
If
find(u) == find(v)
then u and v are already connected.
Adding this edge creates a cycle.

3. Dynamic Connectivity
Questions like:
Connect two computers.
Are two computers in the same network?

DSU answers these efficiently.

4. Connected Components


"Whatever you want to end up in the same group, make those your DSU nodes."
Choose as DSU nodes the things that should end up in the same group.
Or:
Make the objects you want to connect into DSU nodes.
Or even:
***Ask yourself: "What am I trying to group together?" Those become the DSU nodes.

For example: (leetcode:721)
Accounts Merge: Accounts with common emails should end up together → accounts can be DSU nodes.
Accounts Merge (another approach): Emails belonging to the same person should end up together → emails can also be DSU nodes.

Whenever something should happen only if two components become one, let union() return True or False.

Example: Kruskal's MST
For every edge,
if union(u, v):
    mst_weight += weight


Whenever you need to know the number of connected components at any point, maintain a count variable. Increase it whenever a new independent node/component is added. Decrease it by 1 only when union() successfully merges two different components.

count = 0

# New node/component appears
count += 1

# Components merge
if union(u, v):
    count -= 1


If the DSU nodes are not integers (e.g., grid cells like [row, col]), use dictionaries for parent and size instead of arrays. Convert each node to a tuple before storing it because lists are unhashable and cannot be used as dictionary keys.

Example:

parent[(row, col)] = (row, col)
size[(row, col)] = 1

or if you have a list:

node = tuple([row, col])
parent[node] = node
size[node] = 1

for No Of Islands problem in GFG, there is an other approach :
Instead of using (row, col) as the DSU node, convert every cell into a unique integer.

Formula
node = row * cols + col

Example for a 3 x 4 grid:

0  1  2  3
4  5  6  7
8  9 10 11

If you're at (2,1) then ,node = 2*4 + 1 = 9
Now DSU becomes very simple:
parent = list(range(rows * cols))
size = [1] * (rows * cols)
Neighbor:
adj = nrow * cols + ncol
Then
union(node, adj)
This is the approach used in most editorials because arrays are slightly faster than dictionaries.

Every DSU node must have a unique integer ID.
If you can assign a unique number to every entity, then you can use arrays (parent and size) instead of dictionaries.

In almost every DSU problem, find() and union() remain the same. The main challenge is identifying the correct DSU nodes and deciding when to call union().

Union by Size vs. Union by Rank:
The union() operation in a Disjoint Set Union (DSU) can be implemented using either union by size or union by rank. Both achieve nearly the same time complexity with path compression. Union by size is often preferred because it maintains the size of each connected component, which can be useful for solving problems that require component sizes in addition to efficient unions.

--------------------------------------------------------------
Tip: Finding the Diameter of a Tree (Two DFS/BFS Method)
Run DFS/BFS from any arbitrary vertex (say 0) and find the farthest vertex A.
Run DFS/BFS again from A and find the maximum distance reached.
That maximum distance is the diameter of the tree.
The diameter of a graph (sometimes called the width) is the number of edges on the longest path between two vertices in the graph.
If the graph contains cycles, this approach is not valid.


Rule to remember
Normal DFS (connected components, cycle detection, BFS-like traversal):
✅ Don't remove node from visited.
Each node should be visited only once.
Backtracking DFS (Hamiltonian Path, N-Queens, Rat in a Maze, All Paths):
✅ Always remove node from visited



Rule to remember: 
Destination cell(in matrix) has a fixed cost → No edge relaxation is needed (for this class of problems).
Whenever a vertex can be reached through multiple paths with different costs, you need edge relaxation or Different moves/edges have different costs → Edge relaxation is required.




Mother Vertex:
A mother vertex in a graph is a vertex from which you can reach every other vertex in the graph by following directed edges.
If such a vertex exists, the graph is said to have a mother vertex (it may have more than one, especially in an undirected/strongly connected graph).

property:
If a mother vertex exists in the graph, it must be present in the last finished vertex of a DFS traversal (the vertex where DFS finishes last).( please refer to FindMotherVertex.py)
We must verify it by running DFS one more time starting from the candidate. If this DFS visits all V vertices, then the candidate is the mother vertex. Otherwise, no mother vertex exists, so we return -1.


# Mistakes:
 
 1) Before building the adjacency list , see wheather it is directed or undirected graph.
 2) In directed graph ,it is mandatory to check wheather the node is present or not in adjacency list . and for UD graphs better to check always to avoid error.
 
