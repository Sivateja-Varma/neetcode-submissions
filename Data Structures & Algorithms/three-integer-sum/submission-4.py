class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        sorted_num=sorted(nums)
        res=[]
        
        for i,j in enumerate(sorted_num):
            if i>0 and sorted_num[i-1]==j:
                continue
            start=i+1
            stop=len(sorted_num)-1    
            while start<stop:
                if j+sorted_num[start]+sorted_num[stop]>0:
                    stop-=1
                elif j+sorted_num[start]+sorted_num[stop]<0:
                    start+=1
                else:
                    res.append([j,sorted_num[start],sorted_num[stop]]) 
                    start+=1
                    while start<stop and        sorted_num[start]==sorted_num[start-1]:
                        start+=1                 
    
        return res        

#o(n^2)

        