class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        returned = [];
        prefix = 1;
        for i in range(0, len(nums)):
            returned.append(prefix)
            prefix = prefix * nums[i]
        postfix = 1; 
        for j in range(len(nums)-1, -1, -1):
            returned[j] = postfix * returned[j]
            postfix = postfix * nums[j]
            #print(postfix)
        
        return returned