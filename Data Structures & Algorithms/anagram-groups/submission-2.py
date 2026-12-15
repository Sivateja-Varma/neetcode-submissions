class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        storage={}
        for i in strs:
            sorted_word=sorted(i)
            word="".join(sorted_word)
            if word in storage:
                storage[word].append(i)
            else:
                storage[word]=[i]
        return list(storage.values())            

                  
       

        