"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals.sort()
        maxEnd = intervals[0][1]
        for i in range (1, len(intervals)):
            if intervals[i][0] < maxEnd:
                return False
            maxEnd = max(maxEnd, intervals[i][1])
        return True
    