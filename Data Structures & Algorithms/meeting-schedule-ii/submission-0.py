"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        start = []
        end = []
        for interval in intervals:
            start.append(interval.start)
        for interval in intervals:
            end.append(interval.end)
        s = e = 0
        count = 0
        maxCount = 0
        start = sorted(start)
        end = sorted(end)
        while s < len(start):
            if start[s] < end[e]:
                count = count + 1
                maxCount = max(maxCount, count)
                s = s + 1
            else:
                count = count - 1
                e = e + 1
        return maxCount