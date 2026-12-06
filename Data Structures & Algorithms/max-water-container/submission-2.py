class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = 0
        r = len(heights)-1
        most = 0
        while l < r:
            water = min(heights[l], heights[r]) * (r-l)
            most = max(most, water)
            if heights[l] < heights[r]:
                l = l + 1
            else:
                r = r - 1
        return most