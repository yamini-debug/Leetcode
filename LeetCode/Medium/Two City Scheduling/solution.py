from typing import List

class Solution:
    def twoCitySchedCost(self, costs: List[List[int]]) -> int:
        costs.sort(key=lambda x: x[0] - x[1])   # best for A comes first

        n = len(costs) // 2
        total = 0

        for i in range(n):
            total += costs[i][0]        # first half goes to A
            total += costs[i + n][1]    # second half goes to B

        return total