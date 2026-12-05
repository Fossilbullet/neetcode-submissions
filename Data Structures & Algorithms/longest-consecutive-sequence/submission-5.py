class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numsSet = set(nums)
        longest = 0

        for num in numsSet:
            length = 0
            if(num-1 not in numsSet):
                while(num in numsSet):
                    length = length + 1
                    num = num + 1
            
            if length > longest:
                longest = length
        
        return longest