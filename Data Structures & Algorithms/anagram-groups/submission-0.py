class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        final={}
        for string in strs:
            word="".join(sorted(string))
            if word in final:
                final[word].append(string)
            else:
                final[word]=[string]
        return list(final.values())                           



        