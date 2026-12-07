class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        freq = [[] for i in range(0, (len(nums)+1))]

        for num in nums:
            count[num] = count.get(num, 0) + 1

        for key, value in count.items():
            freq[value].append(key)
        
        res = []
        for i in range(len(freq)-1, -1, -1):
            numbers = freq[i]
            for j in range(len(numbers)):
                res.append(numbers[j])
                if len(res) == k:
                    return res
                