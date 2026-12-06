class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        numMap = {1:0, 0:0}
        maxLen = 0
        l = 0
        for r in range(len(nums)):
            numMap[nums[r]] = numMap[nums[r]] + 1
            numOnes = numMap[1]
            winLen = r - l + 1
            while winLen - numOnes > k:
                numMap[nums[l]] = numMap[nums[l]] - 1
                l = l + 1
                numOnes = numMap[1]
                winLen = r - l + 1
            maxLen = max(maxLen, winLen)
        return maxLen