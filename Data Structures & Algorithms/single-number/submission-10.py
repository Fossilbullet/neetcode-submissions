class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        overallnum = nums[0]
        for i in range(1, len(nums)):
            overallnum = overallnum ^ nums[i];
        
        return overallnum
        
        