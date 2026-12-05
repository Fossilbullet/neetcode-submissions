class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        founddups = []
        resset = set()

        for i in range(0, len(nums)):
            if nums[i] in resset:
                resset.remove(nums[i])
            else:
                resset.add(nums[i])
        
        print(resset)

        return resset.pop()

        
        