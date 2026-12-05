class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        beforeproducts = [0] * len(nums)
        afterproducts = [0] * len(nums)
        returnedarr = [0] * len(nums)

        for i in range(0, len(nums)):
            if(i == 0):
                beforeproducts[i] = nums[i]
            else:
                beforeproducts[i] = beforeproducts[i-1] * nums[i]
            
        for j in range(len(nums)-1, -1, -1):
            if(j == len(nums)-1):
                afterproducts[j] = nums[j]
            else:
                afterproducts[j] = afterproducts[j+1] * nums[j]


        for i in range(0, len(nums)):
            if(i == 0):
                returnedarr[i] = afterproducts[i+1]
            elif(i == len(nums)-1):
                returnedarr[i] = beforeproducts[i-1]
            else:
                returnedarr[i] = beforeproducts[i-1] * afterproducts[i+1]
        
        return returnedarr