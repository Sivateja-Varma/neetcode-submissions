class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res=[]
        sorted_array=sorted(nums)
        for i,o in enumerate(sorted_array):
            if i>0 and sorted_array[i-1]==o:
                continue
            k=i+1
            l=len(sorted_array)-1    
            while k<l:
                if o+sorted_array[l]+sorted_array[k]>0:
                    l-=1
                elif  o+sorted_array[l]+sorted_array[k]<0:  
                    k+=1
                else:
                    res.append([o,sorted_array[k],sorted_array[l]]) 
                    k+=1
                    while sorted_array[k-1]==sorted_array[k] and k<l:
                        k+=1


        return res        


        