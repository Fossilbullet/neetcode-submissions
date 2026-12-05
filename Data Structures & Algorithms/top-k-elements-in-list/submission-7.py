class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashmap = {}
        returnedArr = []

        for number in nums:
            hashmap[number] = hashmap.get(number, 0) + 1
        
        sortedNums = sorted(hashmap.items(), key= lambda x: -x[1])
        for i in range(k):
            returnedArr.append(sortedNums[i][0])


        return returnedArr
        