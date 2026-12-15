class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        no_dupes=set(nums)
        longest=0
        for i in no_dupes:
            if i-1 not in no_dupes:
                length=0
                while i+length in no_dupes:
                    length+=1 
                longest=max(longest,length)
        return longest        

                        
       