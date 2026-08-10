
# leetcode Queue Reconstruction by Height
# read about lambda function,key parameters and list.insert() 
class Solution:
    def reconstructQueue(self, people: List[List[int]]) -> List[List[int]]:
        people.sort(key=lambda x :( -x[0],x[1]))
        ans=[]
        for height,cnt in people:
            ans.insert(cnt,[height,cnt])
        return ans


        