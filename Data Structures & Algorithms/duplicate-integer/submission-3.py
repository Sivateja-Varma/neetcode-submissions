class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        storage=set()
        for i in nums:
            if i not in storage:
                storage.add(i)
            else:
                return True
        else:
            return False        

                    
# time complexity O(n)
# space complexity O(n)         