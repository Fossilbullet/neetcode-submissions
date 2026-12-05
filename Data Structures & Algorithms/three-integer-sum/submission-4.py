class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        returned = []
        nums.sort()
        for i in range(len(nums)):
            if(nums[i] > 0):
                break
            if(i > 0 and (nums[i-1] == nums[i])):
                print("happened")
                continue

            firstval = nums[i]
            first = i+1
            last = len(nums) - 1
            while(first < last):
                totalsum = firstval + nums[first] + nums[last]
                if totalsum > 0:
                    last = last - 1
                elif totalsum < 0:
                    first = first + 1
                else:
                    print(firstval, first, last)
                    returned.append([firstval, nums[first], nums[last]])
                    first = first + 1
                    while(first<last and first > 0 and (nums[first-1] == nums[first])):
                        first = first + 1

        return returned   