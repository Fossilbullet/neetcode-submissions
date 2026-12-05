class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashm = {}
        for i in range(0, len(nums)):
            if((target-nums[i]) in hashm):
                j = hashm[(target-nums[i])]
                if(i < j):
                    return [i, j]
                else:
                    return[j, i]
            else:
                hashm[nums[i]] = i