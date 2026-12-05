class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        containedelements = set()
        for num in nums:
            if(num in containedelements):
                return True
            else:
                containedelements.add(num)
        
        return False