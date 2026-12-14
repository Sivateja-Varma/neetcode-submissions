class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        storage={}

        for i in range(len(nums)):
            if target-nums[i] not in storage:
                storage[nums[i]]=i
            else:
                return [storage.get(target-nums[i]),i]    

                

         
       
#time complexity O(n)
#space complexity O(n)                    