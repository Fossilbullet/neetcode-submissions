class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}
        for ind in range(len(nums)):
            curr = nums[ind]
            if target-curr in hashmap:
                return [hashmap[target-curr], ind]
            else:
                hashmap[nums[ind]] = ind

        return None 
        