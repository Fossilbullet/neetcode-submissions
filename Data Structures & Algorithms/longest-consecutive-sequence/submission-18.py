class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0

            
        hashmap = {}
        minElement = float("inf")
        maxElement = float("-inf")
        for i in range(len(nums)):
            hashmap[nums[i]] = hashmap.get(nums[i], 0) + 1
            minElement = min(minElement, nums[i])
            maxElement = max(maxElement, nums[i])
        
        maxSequence = 0
        count = 0
        for i in range(minElement, maxElement+1):
            if i in hashmap:
                print("working")
                count += 1
            else:
                maxSequence = max(maxSequence, count)
                count = 0
        maxSequence = max(maxSequence, count)
        return maxSequence