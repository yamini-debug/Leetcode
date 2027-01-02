from typing import List

class Solution:
    def maximumUnits(self, boxTypes: List[List[int]], truckSize: int) -> int:
        boxTypes.sort(key=lambda x: x[1], reverse=True)  # most units first

        total = 0

        for boxes, units in boxTypes:
            take = min(boxes, truckSize)   # take only what fits
            total += take * units
            truckSize -= take              # space left

            if truckSize == 0:             # truck is full
                break

        return total