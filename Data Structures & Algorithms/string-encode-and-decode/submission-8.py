class Solution:

    def encode(self, strs: List[str]) -> str:
        string_combined="".join(f"{len(str)}#{str}"for str in strs)
        print(string_combined)
        return string_combined
    
    def decode(self, s: str) -> List[str]:  
        res,i=[],0
        while i <len(s):
            delimeter_pos=i
            while s[delimeter_pos]!="#":
                delimeter_pos+=1
            length=int(s[i:delimeter_pos])

            word=s[delimeter_pos+1:delimeter_pos+1+length]
            res.append(word)
            i=delimeter_pos+1+length
       


        return res
         
#time complexity O(n)
#space complexity O(n)
