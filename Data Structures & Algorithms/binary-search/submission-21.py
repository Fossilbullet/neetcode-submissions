class Solution:
    def search(self, nums: List[int], target: int) -> int:
        lower = 0
        upper = len(nums)-1

        if(len(nums) == 1):
            if(nums[0] == target):
                return 0
            else:
                return -1

        while(lower <= upper):
            checkindex = lower + int((upper-lower)/2)
            if(nums[checkindex] == target):
                return checkindex
            elif(nums[checkindex] > target):
                upper = checkindex - 1
            else:
                lower = checkindex + 1
        
        return -1

