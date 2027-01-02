class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        if sum(gas) < sum(cost):      # not enough fuel in total
            return -1

        start = 0
        tank = 0

        for i in range(len(gas)):
            tank += gas[i] - cost[i]  # fill up, then drive
            if tank < 0:              # couldn't reach the next station
                start = i + 1         # try starting from there
                tank = 0              # with an empty tank

        return start