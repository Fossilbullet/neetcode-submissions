class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seenElements = set()
        for i in nums:
            if i in seenElements:
                return True
            seenElements.add(i)

        return False
        
        