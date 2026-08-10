
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:

        heap=[]
        d={}
        for i in tasks:
            if i not in d:
                d[i]=0
            d[i]+=1 
        for i in d:
            heapq.heappush(heap,(-1*d[i],i))
        
        queue=deque() 
        time=0 
        s=set()
        while heap or queue:
            if heap:
                freq,char=heapq.heappop(heap)
                freq+=1 
                if freq!=0:
                    queue.append((freq,char))
                    s.add(time+n+1)
            time+=1
            if time in s:
                f,c=queue.popleft()
                heapq.heappush(heap,(f,c))
        return time 


            
            




      