class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        gonethrough = set()
        for num in nums:
            if num in gonethrough:
                return True
            gonethrough.add(num)
        return False