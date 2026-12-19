class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) < 2:
            return len(nums)
        nums = sorted(list(set(nums)))
        print(nums)
        longestSeq = 0
        currSeq = 0
        for i in range(1, len(nums)):
            if nums[i] == nums[i-1]+1:
                currSeq += 1
            else:
                longestSeq = max(longestSeq, currSeq)
                currSeq = 0
        return max(currSeq, longestSeq)+1