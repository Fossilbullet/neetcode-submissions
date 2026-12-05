class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequencies = dict()
        frequencynum = [[] for _ in range(len(nums)+1)]

        for i in nums:
            if i in frequencies:
                frequencies[i] = frequencies[i] + 1
            else:
                frequencies[i] = 1

        for key, val in frequencies.items():
            print(key, val)
            frequencynum[val].append(key)
            print(frequencynum[val])
        
        returnedList = []

        endcond = k
        for j in range (len(nums), 0, -1):
            for k in frequencynum[j]:
                if endcond == 0:
                    break
                returnedList.append(k)
                endcond = endcond - 1

        return returnedList


