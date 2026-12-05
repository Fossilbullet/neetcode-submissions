class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        returnedArr = [1] * len(nums)

        prefix = 1
        for i in range(len(nums)):
            returnedArr[i] = prefix
            prefix *= nums[i]
        
        print(returnedArr)

        postfix = 1
        for i in range(len(nums)-1, -1, -1):
            returnedArr[i] *= postfix
            postfix *= nums[i]

        print(returnedArr)
        
        return returnedArr