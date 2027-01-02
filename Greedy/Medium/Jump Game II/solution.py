class Solution:
    def jump(self, nums: List[int]) -> int:
        jumps = end = farthest = 0

        for i in range(len(nums) - 1):
            farthest = max(farthest, i + nums[i])
            if i == end:          # current zone finished
                jumps += 1
                end = farthest    # next zone ends here

        return jumps