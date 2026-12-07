class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        dp = {}             # ind, sum
        def bt(i, curr):
            if (i, curr) in dp: return dp[(i, curr)]
            if i == len(nums):
                return 1 if curr == target else 0
            dp[(i, curr)] = (
                bt(i + 1, curr + nums[i]) + 
                bt(i + 1, curr - nums[i])
            )
            return dp[(i, curr)]
        return bt(0, 0)