class Solution:
    def search(self, nums: List[int], target: int) -> int:
        lowerind = 0
        higherind = len(nums)-1
        checkindex = int((higherind-lowerind)/2)

        if(len(nums) == 1):
            if(nums[0] == target):
                return 0
            else:
                return -1

        while(lowerind <= higherind):
            checkindex = lowerind + int((higherind-lowerind)/2)
            if(nums[checkindex] == target):
                return checkindex
            elif(nums[checkindex] > target):
                higherind = checkindex-1
            else:
                lowerind = checkindex+1
        
        return -1;

