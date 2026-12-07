class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        add = 0
        runningSum = 0
        start = 0
        for i in range(len(gas)):
            net = gas[i] - cost[i]
            add = add + net
            if add < 0:
                start = i + 1
                add = 0
            runningSum = runningSum + net
        if runningSum >= 0:
            return start
        return -1