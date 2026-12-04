class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nmap = {}
        for i in range(len(nums)):
            desired = target - nums[i]
            if desired in nmap:
                return [nmap[desired], i]
            else:
                nmap[nums[i]] = i
        return -1