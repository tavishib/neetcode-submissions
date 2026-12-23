class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        numMap = {}
        for num in nums:
            if num in numMap:
                numMap[num] += 1
            else:
                numMap[num] = 1
        sortedList = sorted(numMap, key = lambda x : numMap[x], reverse = True)
        return sortedList[:k]