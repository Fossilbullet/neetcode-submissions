class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        summ = 0
        compare = 0

        for i in range(0, len(nums)):
            summ = summ + nums[i]
            compare = compare + i + 1

        return(compare-summ)

        
