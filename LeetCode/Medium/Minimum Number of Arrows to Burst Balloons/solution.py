class Solution:
    def findMinArrowShots(self, points: List[List[int]]) -> int:
        points.sort(key=lambda x: x[1])   # sort by end

        arrows = 0
        arrow_x = float('-inf')

        for start, end in points:
            if start > arrow_x:       # current arrow misses it
                arrows += 1
                arrow_x = end         # shoot at its end

        return arrows