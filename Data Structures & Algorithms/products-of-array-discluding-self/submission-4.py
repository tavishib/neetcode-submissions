class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefixes = [1] * len(nums)
        suffixes = [1] * len(nums)

        prefixes[0] = nums[0]
        for i in range(1, len(nums)):
            prefixes[i] = prefixes[i-1] * nums[i]
        
        suffixes[-1] = nums[-1]
        for i in range(len(nums)-2, -1, -1):
            suffixes[i] = suffixes[i+1] * nums[i]
        
        ans = [1] * len(nums)
        for i in range(len(nums)):
            if i == 0:
                ans[i] = suffixes[i+1]
            elif i == len(nums)-1:
                ans[i] = prefixes[i-1]
            else:
                ans[i] = suffixes[i+1] * prefixes[i-1]

        return ans