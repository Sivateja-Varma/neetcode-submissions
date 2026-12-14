class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        storage={}
        if len(s)!=len(t):
            return False
        for i in s:
            if i not in storage:
                storage[i]=1
            else:
                storage[i]+=1    

        for j in t:
            if j not in storage:
                return False
            if j in storage and storage[j]>0:
                storage[j]-=1
            else:
                return False
        else:
            return True                        
               

      

#time complexity is O(n)
#space complexity is O(n)                                  
        