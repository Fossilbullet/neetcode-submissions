class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        if len(intervals) == 0:
            return []
        intervals.sort()
        res = []
        leftInterval = intervals[0]

        for i in range(1, len(intervals)):
            rightInterval = intervals[i]
            if rightInterval[0] <= leftInterval[1]:
                if rightInterval[1] > leftInterval[1]:
                    leftInterval[1] = rightInterval[1]
            else:
                res.append(leftInterval)
                leftInterval = intervals[i]

        res.append(leftInterval)
        return res