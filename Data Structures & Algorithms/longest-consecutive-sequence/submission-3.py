class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        longest = 0

        for num in numSet:
            length = 0
            if((num-1) not in numSet):
                while(num in numSet):
                    num = num + 1
                    length = length + 1

            if(length > longest):
                longest = length
        
        return longest
