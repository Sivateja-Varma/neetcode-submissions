class Solution:

    def encode(self, strs: List[str]) -> str:
        string="".join(f"{len(s)}#{s}" for s in strs)
        return string #delimeter cannot split on common symbols 
       
    
    def decode(self, s: str) -> List[str]: 
        final=[]
        i=0
        while i<len(s):
            finder=i
            while s[finder] != "#":
                finder+=1
            length=int(s[i:finder])
            final.append(s[finder+1:finder+1+length])
            i=finder+1+length
        return final    
                


        #here i am adding delimeter_pos+1+length beacuse i must get the length after the delimeter if length is 5 and delimeter is 1 i must go till 5+1+1=7 beacuse the word starts from 2 right 
            
#time complexity O(n)
#space complexity O(n)
