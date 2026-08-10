
#leetcode , Number of Ways to Arrive at Destination
# When should you use this technique?
# Whenever a problem asks:
# Count the number of shortest paths.
# Count the number of minimum-cost ways.
# Count the number of minimum-time routes.
# Count the number of optimal paths in a graph.
# Count paths that achieve the best value (minimum/maximum) computed by Dijkstra, BFS, or DP.
# ways[i] = Number of shortest paths from the source to node i.


class Solution:
    def countPaths(self, n: int, roads: List[List[int]]) -> int:
        

        graph={}
        for u,v,t in roads:
            if u not in graph:
                graph[u]=[]
            if v not in graph:
                graph[v]=[]
            graph[u].append([v,t])
            graph[v].append([u,t])
        
        dist=[float("inf")]*n 
        dist[0]=0 
        MOD=10**9+7 
        heap=[]
        heapq.heappush(heap,(0,0))
        ans=0 
        ways=[0]*n
        ways[0]=1
        
        while heap:
            distance,node=heapq.heappop(heap) 
            if dist[node]>distance:
                continue 
            if node not in graph:
                graph[node]=[]
            for neighbour,time in graph[node]:
                if distance+time<dist[neighbour]:
                    ways[neighbour]=ways[node]
                    dist[neighbour]=distance+time 
                    heapq.heappush(heap,(dist[neighbour],neighbour))
                elif distance+time==dist[neighbour]:
                    ways[neighbour]+=ways[node]

        return ways[n-1]%MOD
            

