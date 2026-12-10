class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        length=len(nums)
        ans=[1]*length
        prefix=1
        for i in range(length):
            ans[i]*=prefix
            prefix*=nums[i] 
        postfix = 1    
        for j in range(length-1,-1,-1):
            ans[j]*=postfix 
            postfix*=nums[j] 
        return ans      