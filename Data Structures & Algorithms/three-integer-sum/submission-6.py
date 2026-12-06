class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        ans = []
        nums = sorted(nums)
        nmap = {}
        for i in range(len(nums)):
            if nums[i] in nmap:
                continue
            nmap[nums[i]] = i
            desired = 0 - nums[i]
            l, r = i + 1, len(nums) - 1
            while l < r:
                addition = nums[l] + nums[r]
                if addition == desired:
                    ans.append([nums[i], nums[l], nums[r]])
                    prevl = nums[l]
                    while nums[l] == prevl and l < r:
                        l = l + 1
                    r = r - 1
                elif addition > desired:
                    r = r - 1
                else:
                    l = l + 1
        return ans