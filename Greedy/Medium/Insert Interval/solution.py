from typing import List

class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        result = []
        i = 0
        n = len(intervals)
        start, end = newInterval

        # 1. completely before
        while i < n and intervals[i][1] < start:
            result.append(intervals[i])
            i += 1

        # 2. overlapping: stretch the new interval
        while i < n and intervals[i][0] <= end:
            start = min(start, intervals[i][0])
            end = max(end, intervals[i][1])
            i += 1
        result.append([start, end])

        # 3. completely after
        result.extend(intervals[i:])
        return result