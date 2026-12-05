class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dict1 = dict()
        for i in range(0, len(nums)):
            if(nums[i] not in dict1):
                dict1[nums[i]] = i
            remaindernum = (target-nums[i])
            if(remaindernum in dict1):
                remainderind = dict1[(target-nums[i])]
                if(i != remainderind):
                    return ([remainderind, i])
         