class Solution:
    def findMinArrowShots(self, points: List[List[int]]) -> int:
        points = sorted(points, key = lambda x: x[0])
        start = points[0][0]
        end = points[0][1]
        ans = []
        for interval in points:
            if interval[0] <= end:
                if interval[1] < end:
                    end = interval[1]
            else:
                ans.append([start, end])
                start = interval[0]
                end = interval[1]
        ans.append([start, end])
        return len(ans)