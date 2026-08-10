# we can also use minheap (stops,node,distance).
# don't stop when you reach destination ,stop when you are out of stops.
import heapq
class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        graph={}
        for u,v,weight in flights:
            if u not in graph:
                graph[u]=[]
            graph[u].append([v,weight])

        dist=[float("inf")]*n 
        dist[src]=0 
        queue=deque() 
        queue.append((src,0,k+1))
        while queue:
            node,distance,stops=queue.popleft() 
            if stops==0:
                continue 
            if node not in graph:
                graph[node]=[]
            for neighbour,weight in graph[node]:
                if distance+weight<dist[neighbour]:
                    dist[neighbour]=distance+weight 
                    queue.append((neighbour,dist[neighbour],stops-1))

        return -1 if dist[dst]==float("inf") else dist[dst]

        