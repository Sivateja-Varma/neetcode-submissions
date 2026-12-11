import re
class Solution:
    def isPalindrome(self, s: str) -> bool:
        lowered_string=s.lower()
        space_rem=lowered_string.replace(" ","")
        clean=re.sub(r'[^a-zA-Z0-9]', '', space_rem)
        start=0
        end=len(clean)-1
        while start<=end:
            if clean[start]!=clean[end]:
                return False
            start+=1
            end-=1    
        else:
            return True        
