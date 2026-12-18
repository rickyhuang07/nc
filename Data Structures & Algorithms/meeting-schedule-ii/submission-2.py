"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if not intervals:
            return 0
        intervals.sort(key = lambda x: x.end)
        res = 0
        latest = Interval(intervals[0].start, intervals[0].end)
        for interval in intervals:
            if interval.start < latest.end:
                res += 1
                latest.start = interval.start
                latest.end = interval.end
            else:
                latest.end = interval.end
                latest.start = min(latest.start, interval.start)
        return res