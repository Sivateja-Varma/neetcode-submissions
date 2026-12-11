class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        storage={}
        res=[]
        for i in nums:
            if i in storage:
                storage[i]+=1
            else:
                storage[i]=1
        top = sorted(storage.items(),key=lambda x:x[1],reverse=True)
        # only_keys=list(map(lambda x:x[0],top))
        # print(only_keys)

        for i in range(k):
            res.append(top[i][0])
        return res    

               
#time complexity O(n)
#space complexity O(n)
        