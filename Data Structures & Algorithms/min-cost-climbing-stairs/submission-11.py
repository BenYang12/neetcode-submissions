class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        # cost[i] = cost of taking step from ith floor
        # after paying -> take 1 or 2 steps
        # choose to start at index 0 or 1
        # return min cost to reach top of staircase

        # Input: cost = [1,2,3] _ 
        # dp = 0 0 _ _ 
        # Output: 2

        # TC: O(n)
        # SC: O(1)

        # Bottom-up DP aka tabulation (Space Optimized)
        # dp[i] = cost to reach ith step
        # can reach step i from i - 1 or i - 2

        # prev2: min cost to reach step i - 2
        # prev1: min cost to reach step i - 1
        prev2, prev1 = 0, 0
        for i in range(2, len(cost) + 1):
            curr = min(prev1 + cost[i-1], prev2 + cost[i-2])
            prev2, prev1 = prev1, curr
        
        return prev1
        
        
        
         
        

        

      



        



        





        

        #1-D DP -> let dp[i] represent cost to reach ith step
        # cost = [1,2,3] goal
        # dp = 0 0 _ _ 
        # we can come from i - 1 or i - 2
        # return last element in dp

       