"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        minRooms = 0
        count = 0
        startElements = []
        endElements = []
        startpointer = 0
        endpointer = 0

        for interval in intervals:
            startElements.append(interval.start)
            endElements.append(interval.end)

        startElements.sort()
        endElements.sort()

        print(startElements)
        print(endElements)

        while(startpointer < len(startElements) and endpointer < len(endElements)):
            if startElements[startpointer] < endElements[endpointer]:
                count += 1
                startpointer += 1
                minRooms = max(minRooms, count)
            else:
                count -= 1
                endpointer += 1
        
        return minRooms

        