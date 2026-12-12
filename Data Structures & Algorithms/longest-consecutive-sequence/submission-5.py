class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        no_dupes=set(nums)
        sequence_long=0
        for i in nums:
            if i-1 not in no_dupes:
                length=0
                while i+length in no_dupes:
                    length+=1
                sequence_long=max(sequence_long,length)
        return sequence_long                  
       