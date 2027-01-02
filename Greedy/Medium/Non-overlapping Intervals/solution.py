class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda x: x[1])   # sort by end

        removed = 0
        last_end = float('-inf')

        for start, end in intervals:
            if start >= last_end:      # no overlap, keep it
                last_end = end
            else:                      # overlap, remove it
                removed += 1

        return removed