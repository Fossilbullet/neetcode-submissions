class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numsset = set(nums)
        longestCon = 0
        for num in numsset:
            if(num - 1 not in numsset):
                currnum = num
                length = 0
                while(currnum in numsset):
                    length = length + 1
                    currnum = currnum + 1
                
                if(length > longestCon):
                    longestCon = length

        return longestCon