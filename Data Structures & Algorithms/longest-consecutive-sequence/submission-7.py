class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) < 2:
            return len(nums)
        myset = sorted(set(nums))
        l = 0
        r = 1
        currmax = 0
        while r < len(myset):
            if myset[r] != myset[r-1] + 1:
                currmax = max(r-l, currmax)
                l = r
                r = l + 1
            else:
                r = r + 1
        return max(currmax, r-l)