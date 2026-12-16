class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        ans = [-1] * len(arr)
        maxSeen = arr[-1]
        for i in range(len(arr)-2, -1, -1):
            temp = maxSeen
            maxSeen = max(arr[i], maxSeen)
            ans[i] = temp
        return ans