class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        i = 0
        j = len(numbers)-1

        while i < j:
            potentialSum = numbers[i] + numbers[j]
            if potentialSum == target:
                return [i+1, j+1]
            elif potentialSum > target:
                j -= 1
            else:
                i += 1