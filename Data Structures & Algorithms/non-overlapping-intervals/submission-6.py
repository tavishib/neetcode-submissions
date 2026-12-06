class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals = sorted(intervals, key = lambda x : x[0])
        compare = []
        start = intervals[0][0]
        end = intervals[0][1]
        for interval in intervals:
            if interval[0] < end:
                if end > interval[1]:
                    start = interval[0]
                    end = interval[1]
                continue
            compare.append([start, end])
            start = interval[0]
            end = interval[1]
        compare.append([start, end])
        return len(intervals) - len(compare)