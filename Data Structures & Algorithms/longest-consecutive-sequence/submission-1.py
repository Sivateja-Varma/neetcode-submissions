class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        noDupe=set(nums)
        longest=0
        for i in nums:
            if i-1 not in noDupe:
                length=0
                while (i+length) in noDupe:
                    length+=1
                longest=max(longest,length)
        return longest            
            