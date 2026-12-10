class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        storage={}
        for i,j in enumerate(nums):
            if target-j in storage:
                return [storage.get(target-j),i]
            else:
                storage[j]=i    
       
#time complexity O(n)
#space complexity O(n)                    