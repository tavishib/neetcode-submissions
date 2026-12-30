"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        if len(intervals) < 2:
            return True

        intervalList = []
        for interval in intervals:
            intervalList.append([interval.start, interval.end])

        intervalList = sorted(intervalList)
        end = intervalList[0][1]
        for i in range(1, len(intervalList)):
            if intervalList[i][0] < end:
                return False
            end = intervalList[i][1]
        
        return True