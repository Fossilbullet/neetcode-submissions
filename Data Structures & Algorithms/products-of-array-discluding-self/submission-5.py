class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        previousProducts = [0] * len(nums)
        futureProducts = [0] * len(nums)
        returnedArr = []

        previousProducts[0] = nums[0]
        futureProducts[-1] = nums[-1]
        print(futureProducts)

        for i in range(1, len(nums)):
            print(previousProducts[i-1], nums[i])
            previousProducts[i] = previousProducts[i-1] * nums[i]
            print(previousProducts)
        
        for i in range(len(nums)-2, -1, -1):
            #print(futureProducts[i+1], nums[i])
            futureProducts[i] = futureProducts[i+1] * nums[i]
            #print(futureProducts)

        returnedArr.append(futureProducts[1])
        for i in range(1, len(nums)-1):
            returnedArr.append(previousProducts[i-1] * futureProducts[i+1])
        returnedArr.append(previousProducts[-2])
        return returnedArr