class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        final=[]
        storage={}
        for i in nums:
            if i not in storage:
                storage[i]=1
            else:
                storage[i]+=1
        ordered=sorted(storage.items(),key=lambda x:x[1],reverse=True)

        for j in range(k):
            final.append(ordered[j][0])
        return final    

       

               
#time complexity O(n)
#space complexity O(n)
        