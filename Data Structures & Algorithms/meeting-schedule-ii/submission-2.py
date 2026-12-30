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
            end.append(interval.end)
        start = sorted(start)
        end = sorted(end)

        s = e = 0
        numRooms = 0 
        maxRooms = 0
        while s < len(start):
            if start[s] < end[e]:
                numRooms += 1
                maxRooms = max(maxRooms, numRooms)
                s += 1
            else:
                numRooms -= 1
                e += 1
        return maxRooms
