

class Solution:
    def lowerBound(self, arr, target):
        
        low=0 
        high=len(arr) 
        
        
        while low<high:
            mid=(low+high)//2
            
            if arr[mid]>=target:
                high=mid 
            else:
                low=mid+1
        return low
                

                  
        

                  
        
        
        
        
        