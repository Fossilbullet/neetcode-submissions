class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        
        intervals.sort(key=lambda x: x[0])
        mergedArrs = []
        leftArray = intervals[0]

        for i in range(1, len(intervals)):
            rightArray = intervals[i]
            if rightArray[0] <= leftArray[1]:
                if leftArray[1] <= rightArray[1]:
                    leftArray[1] = rightArray[1]
            else:
                mergedArrs.append(leftArray)
                leftArray = intervals[i]
        
        mergedArrs.append(leftArray)

        return mergedArrs