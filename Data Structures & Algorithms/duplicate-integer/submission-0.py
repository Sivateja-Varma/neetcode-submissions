class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        k=set()
        length=len(nums)
        for i in nums:
            if i not in k:
                k.add(i)  
            else:
                return True         
        if len(k)==length:
            return False