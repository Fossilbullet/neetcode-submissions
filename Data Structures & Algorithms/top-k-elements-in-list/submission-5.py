class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        bucketsortarr = [[] for i in range(0, len(nums))]
        hashmap = {}
        returnedarr = []

        for num in nums:
            if(num in hashmap):
                hashmap[num] = hashmap[num] + 1
            else:
                hashmap[num] = 1
        
        for key in hashmap:
            occurences = hashmap[key]
            bucketsortarr[occurences-1].append(key)
        
        counter = k
        access = len(bucketsortarr)-1
        while(counter > 0 and access > -1):
            if(len(bucketsortarr[access]) > 0):
                for i in bucketsortarr[access]:
                    if(counter > 0):
                        returnedarr.append(i)
                        counter = counter - 1
            access = access-1
        
        return returnedarr
        

        
