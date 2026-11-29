class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        # cost[i] = cost of taking step from ith floor
        # after paying -> take 1 or 2 steps
        # choose to start at index 0 or 1
        # return min cost to reach top of staircase

        # Input: cost = [1,2,3]
        # Output: 2


        # Bottom-up DP aka tabulation
        # [1, 2, 3] target
        # dp[i] = cost to reach ith step
        # Base case -> dp = 0 0 1 2 
        # Recurrence -> we can come from i - 1 or i - 2 -> min(dp[i - 1] + cost[i -1], dp[i - 2] + cost[i - 2])
        # return last element in dp
        n = len(cost)
        dp = [0] * (n + 1)

        # base case(s), can start on step 0 or 1 for free
        dp[0] = 0
        dp[1] = 0

        # recurrence
        for i in range(2, n + 1):
            dp[i] = min(cost[i - 1] + dp[i - 1], cost[i - 2] + dp[i - 2])
        return dp[-1]




        



        





        

        #1-D DP -> let dp[i] represent cost to reach ith step
        # cost = [1,2,3] goal
        # dp = 0 0 _ _ 
        # we can come from i - 1 or i - 2
        # return last element in dp

       