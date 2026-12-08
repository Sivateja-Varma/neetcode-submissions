class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        storage={}
        for i,j in enumerate(nums):
            diff=target-j
            if diff in storage:
                return [storage[diff],i]
            else:
                storage[j]=i    
#time complexity O(n^2)
#space complexity O(1)                    