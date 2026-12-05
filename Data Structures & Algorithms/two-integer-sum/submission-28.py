class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}
        for ind in range(len(nums)):
            currNum = nums[ind]
            if target-currNum in hashmap:
                return [hashmap[target-currNum], ind]
            else:
                hashmap[currNum] = ind
        
        return None
            
