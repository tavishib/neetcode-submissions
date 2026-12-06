class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        if len(intervals) < 2:
            return intervals
        ans = []
        intervals = sorted(intervals, key = lambda x: x[0])
        start = intervals[0][0]
        end = intervals[0][1]
        for interval in intervals:
            if interval[0] <= end:
                end = max(end, interval[1])
            else:
                ans.append([start, end])
                start = interval[0]
                end = interval[1]
        ans.append([start, end])
        return ans