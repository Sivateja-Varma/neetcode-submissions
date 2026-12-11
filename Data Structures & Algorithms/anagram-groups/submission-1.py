class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        final = {}
        for i in strs:
            word="".join(sorted(i))
            if word in final:
                final[word].append(i)
            else:
                final[word]=[i]
        return list(final.values())             
       

        