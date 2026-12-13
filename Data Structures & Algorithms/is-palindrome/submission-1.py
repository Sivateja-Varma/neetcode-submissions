import re
class Solution:
    def isPalindrome(self, s: str) -> bool:
        lowered=s.lower()
        space_delete=lowered.replace(" ","")
        characters_delete=re.sub('[^a-zA-Z0-9]',"",space_delete)
        i=0
        j=len(characters_delete)-1
        while i<=j:
            if characters_delete[i]!=characters_delete[j]:
                return False
            i+=1
            j-=1    
        else:
            return True        


                
