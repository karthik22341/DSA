
class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        


        queue=deque()
        visited=set()
        queue.append(("0000",0))
        visited.add("0000")
        dends=set(deadends)
        if "0000"==target:
            return 0
        if "0000" in dends:
            return -1 
        while queue:
            curr,moves=queue.popleft()

            for i in range(4):
                digit = int(curr[i])

                # +1 move
                up = (digit + 1) % 10
                nxt = curr[:i] + str(up) + curr[i+1:]
                if nxt not  in dends and nxt not in visited:
                    if nxt==target:
                        return moves+1
                    queue.append((nxt,moves+1))
                    visited.add(nxt)


                # -1 move
                down = (digit - 1) % 10
                nxt = curr[:i] + str(down) + curr[i+1:]
                if nxt not  in dends and nxt not in visited:
                    if nxt==target:
                        return moves+1
                    queue.append((nxt,moves+1))
                    visited.add(nxt)
        return -1 



                

            

        
            


        
            

                
        