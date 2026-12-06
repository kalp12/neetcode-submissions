class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        dp = [[0] * (len(coins) + 1) for _ in range(amount + 1)]
        dp[0] = [1] * (len(coins) + 1)
        for amt in range(1, amount + 1):
            for i in range(len(coins) - 1, -1, -1):
                dp[amt][i] = dp[amt][i + 1]
                if amt - coins[i] >= 0:
                    dp[amt][i] += dp[amt - coins[i]][i]
        return dp[amount][0]