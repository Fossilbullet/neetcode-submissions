class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        returnedarr = []
        nums.sort()
        
        for i in range(0, len(nums)):
            if(i != 0 and nums[i-1] == nums[i]):
                continue
            currnumber = nums[i]
            l = i + 1
            r = len(nums) - 1
            while(l < r):
            #gotta be a way to skip duplicate triplets
                if((nums[l] + nums[r]) == -currnumber):
                    returnedarr.append([nums[i], nums[l], nums[r]])
                    r = r - 1
                    l = l + 1
                    while(r-1 > 0 and nums[r] == nums[r+1]):
                        r = r - 1
                    while(l+1 < len(nums) and nums[l-1] == nums[l]):
                        l = l + 1
                elif((nums[l] + nums[r]) > -currnumber):
                    r = r - 1
                    while(r-1 > 0 and nums[r] == nums[r+1]):
                        r = r - 1
                else:
                    l = l + 1
                    while(l+1 < len(nums) and nums[l-1] == nums[l]):
                        l = l + 1
                    
        return returnedarr

