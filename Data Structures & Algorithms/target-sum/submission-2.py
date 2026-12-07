class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        dp = [defaultdict(int) for _ in range(len(nums) + 1)]
        dp[0][0] = 1            # there is one way to get to 0 element and 0 sum
        for i in range(len(nums)):
            for curr, cnt in dp[i].items():
                dp[i + 1][curr + nums[i]] += cnt
                dp[i + 1][curr - nums[i]] += cnt
        return dp[len(nums)][target]