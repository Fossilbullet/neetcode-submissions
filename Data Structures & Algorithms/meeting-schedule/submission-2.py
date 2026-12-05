"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:

        intervals.sort(key=lambda Interval: Interval.start)

        for i in range(0, len(intervals)-1):
            interval1 = intervals[i]
            interval2 = intervals[i+1]

            if(interval1.end > interval2.start):
                return False
            if(interval1.end > interval2.end):
                return False
            
        return True;