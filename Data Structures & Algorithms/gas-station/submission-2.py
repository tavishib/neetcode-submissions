class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        arr = []
        add = 0
        for i in range(len(gas)):
            arr.append(gas[i]-cost[i])
            add = add + gas[i]-cost[i]
        if add < 0:
            return -1
        start = 0
        add = 0
        for i in range(len(arr)-1):
            add = add + arr[i]
            if add < 0:
                start = i + 1
                add = 0
        return start
