class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        numset = set(nums)
        numlist = sorted(numset)
        longest = 0
        curr_count = 1
        for i in range(1, len(numlist)):
            if numlist[i] == numlist[i-1]+1:
                curr_count = curr_count + 1
            else:
                longest = max(longest, curr_count)
                curr_count = 1
        return max(longest, curr_count)