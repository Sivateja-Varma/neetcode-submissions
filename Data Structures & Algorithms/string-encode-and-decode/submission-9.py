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
                #we may have double digit length words 
                delimeter_pos+=1
            length=int(s[i:delimeter_pos])

            word=s[delimeter_pos+1:delimeter_pos+1+length] #here i am adding delimeter_pos+1+length beacuse i must get the length after the delimeter if length is 5 and delimeter is 1 i must go till 5+1+1=7 beacuse the word starts from 2 right 
            res.append(word)
            i=delimeter_pos+1+length
       


        return res
         
#time complexity O(n)
#space complexity O(n)
