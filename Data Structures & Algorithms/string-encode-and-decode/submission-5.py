class Solution:

    def encode(self, strs: List[str]) -> str:
        string = "".join(f"{len(word)}#{word}" for word in strs)
        return string 

    def decode(self, s: str) -> List[str]:   
        res,i=[],0
        while i<len(s):
            j=i
            while s[j] != "#":
                j+=1
            length=int(s[i:j])    
            res.append(s[j+1:j+1+length])    
            i=j+1+length
        return res    
#time complexity O(n)
#space complexity O(n)
