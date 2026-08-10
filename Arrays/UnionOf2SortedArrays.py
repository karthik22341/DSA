
#GFG

class Solution:
    def findUnion(self, a, b):
    
        temp1=0
        temp2=0
        out=[]
        while temp1<len(a) and temp2<len(b):
            
                
            if a[temp1]==b[temp2]:
                if not out or out[-1]!=a[temp1]: #to avoid duplicates
                    out.append(a[temp1])
                temp1+=1
                temp2+=1
                
            elif a[temp1]<b[temp2]:
                if not out or out[-1]!=a[temp1]:
                    out.append(a[temp1])
                temp1+=1
                
            else:
                if not out or out[-1]!=b[temp2]:
                    out.append(b[temp2])
                temp2+=1 
                
        while temp2<len(b):
            if not out or out[-1]!=b[temp2]:
                out.append(b[temp2])
            temp2+=1
            
                
        while temp1<len(a):
            if not out or out[-1]!=a[temp1]:
                out.append(a[temp1])
            temp1+=1
            
         
        return out
        