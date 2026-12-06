class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        zeroCount = 0
        maxLen = 0
        l = 0
        for r in range(len(nums)):
            if nums[r] == 0:
                zeroCount = zeroCount + 1
            winLen = r - l + 1
            while zeroCount > k:
                if nums[l] == 0:
                    zeroCount = zeroCount - 1
                l = l + 1
                winLen = r - l + 1
            maxLen = max(maxLen, winLen)
        return maxLen