class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        foundThreeSums = []
        nums = sorted(nums)
        print(nums)
        for i in range(len(nums)-2):
            if i > 0 and nums[i-1] == nums[i]:
                continue
            print(i)
            firstNum = nums[i]
            j = i + 1
            k = len(nums)-1
            while(j < k):
                print(i, j, k)
                if nums[j] + nums[k] == -firstNum:
                    foundThreeSums.append([nums[i], nums[j], nums[k]])
                    j = j + 1
                    while j < k and nums[j-1] == nums[j]:
                        j = j + 1
                    k = k - 1
                while((nums[j] + nums[k]) < -firstNum and j < k):
                    j = j + 1
                while((nums[j] + nums[k]) > -firstNum and k > j):
                    k = k - 1

        return foundThreeSums
