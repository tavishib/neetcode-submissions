class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        numMap = {}
        for i in range(len(nums)):
            desired = target - nums[i]
            if desired in numMap:
                return [numMap[desired], i]
            else:
                numMap[nums[i]] = i
        return -1