class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res=[1]*len(nums)
        total=1
        for i in range(len(nums)):
            res[i]*=total
            total*=nums[i] #this is running total not assignment keep in mind 
        total2=1    
        for j in range(len(nums)-1,-1,-1):
            res[j]*=total2
            total2*=nums[j]
        return res    


        
        # for i in range(len(nums)): -> mysolution not satisfying the constarint
        #     total=1
        #     if i !=0:

        #         back=nums[:i]
        #         for j in back:
        #             total*=j
        #     if i<len(nums)-1:

        #         front=nums[i+1:]
        #         for j in front:
        #             total*=j
        #     res.append(total)
        # return res                          
                 
#never reuse the same variable -> leads to variable shadowing 
             