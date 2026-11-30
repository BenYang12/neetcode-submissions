class Solution:
    # TC: O(amount * len(coins))
    # SC: O(amount)
    def coinChange(self, coins: List[int], amount: int) -> int:
        # coins, return fewest # coins to make up amount
        # infinite number of each coin
        # return -1 if amount of money cannot be made up
        
        # Input: coins = [1,5,10], amount = 12
        # Output: 3

        # Greedy? -> take largest coin possible each time
        # counter example: [1, 3, 4, 5], amount = 7



        # Bottom-up DP:
        # let dp[i] = minimum # of coins to sum to i
        # Base case(s): dp[0] = 0

        # recurrence: for every amount from 1 to amount:
        # for each coin c...
        # if a - c >= 0 -> dp[a] = min(dp[a], 1 + dp[a - c])
        # if dp[amount] is still large, return -1
        # else, return dp[amount]
        dp = [float("inf")] * (amount + 1) # 0... amount
        # 0 1 2 3 4 5 6 7
        dp[0] = 0

        for a in range(1, amount + 1):
            for c in coins:
                if a - c >= 0:
                    dp[a] = min(dp[a], 1 + dp[a - c])
        
        return dp[amount] if dp[amount] != float("inf") else -1

                   


        
        