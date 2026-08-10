

class Solution:
    def triplets(self, arr ):
        # code here
        
        arr.sort()
         
        n=len(arr)
        ans=[]
        
        for idx in  range(n-2):
            if idx>0 and  arr[idx]==arr[idx-1]:
                continue
            
            low=idx+1
            high=len(arr)-1
            target= -1*arr[idx]
            
            while low<high:
                
                if arr[low]+arr[high]==target:
                    ans.append([target*-1,arr[low],arr[high]])
                    low+=1 
                    high-=1
                    
                    while low<high and arr[low]==arr[low-1]:
                        low+=1 
                    while low<high and arr[high]==arr[high+1]:
                        high-=1 
                elif arr[low]+arr[high]>target:
                    high-=1 
                else:
                    low+=1 
        return ans 
       
                
                
                
            
            
            
        
        
            
            
        
                
