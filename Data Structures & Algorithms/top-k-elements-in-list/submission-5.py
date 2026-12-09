class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        storage={}
        answer=[]
        for i in nums:
            if i in storage:
                storage[i]+=1
            else:
                storage[i]=1
        storage_sorted=sorted(storage.items(),key=lambda x:x[1],reverse=True) 

        for i in range(k):
            answer.append(storage_sorted[i][0])       
        return answer                 

        