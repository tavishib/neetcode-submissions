class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        numMap = {}
        for num in nums:
            if num in numMap:
                numMap[num] += 1
            else:
                numMap[num] = 1
        sortedNums = sorted(numMap, key = lambda x: numMap[x], reverse = True)

        ans = []
        for i in range(k):
            ans.append(sortedNums[i])
        return ans