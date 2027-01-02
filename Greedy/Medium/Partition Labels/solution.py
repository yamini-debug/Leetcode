from typing import List

class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        last = {ch: i for i, ch in enumerate(s)}  # last index of each letter

        result = []
        start = end = 0

        for i, ch in enumerate(s):
            end = max(end, last[ch])      # stretch the piece
            if i == end:                  # nothing inside appears later
                result.append(end - start + 1)
                start = i + 1             # begin next piece

        return result