

"""LEETCODE :  3302 , This solution gives TLE .it is not optimal solution .but see the
  approach it is very helpful ."""


class Solution:
    def validSequence(self, word1: str, word2: str) -> List[int]:
        
        m=len(word1) 
        n=len(word2)

        dp=[[[-1]*2 for _ in range(n+1)] for _ in range(m+1)]

        for i in range(m,-1,-1):
            for j in range(n,-1,-1):
                for k in range(2):
                    if i==m or j==n:
                        dp[i][j][k]=0 

        for idx1 in range(m-1,-1,-1):
            for idx2 in range(n-1,-1,-1):
                for use in range(2):
            
                    if word1[idx1]==word2[idx2]:
                        dp[idx1][idx2][use]= 1+dp[idx1+1][idx2+1][use]
                        continue 
                    

                    one= dp[idx1+1][idx2][use]
                    two=0
                    if use:
                        two= 1+ dp[idx1+1][idx2+1][use-1]
                    
                    dp[idx1][idx2][use]= max(one,two) 
        i=0
        j=0
        use=1
        ans=[]
        while i<m and j<n:
            
            if word1[i]==word2[j]:
                ans.append(i) 
                i+=1
                j+=1
                continue

            if use and 1+dp[i+1][j+1][0]==dp[i][j][1]:
                ans.append(i)
                i+=1 
                j+=1
                use=0
                continue 
            
            
            i+=1 
        
        if len(ans)!=n:
            return []

        return ans


                
            
            


            

            



       

        

            


             


        