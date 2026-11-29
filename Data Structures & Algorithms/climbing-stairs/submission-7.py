class Solution:
    def climbStairs(self, n: int) -> int:
        # TC: O(n)
        # SC: O(n)


        # n = number of steps to reach top of staircase (can climb 1 or 2 steps at a time)
        # return number of distinct ways to climb to top

        # Bottom Up DP:
        # to reach step i, can only come from step i-1 or i-2
        # thus, total ways to reach i is sum of ways to reach the previous two steps


        # n = 3
        # top 1 2 _
        

        # edge case ( 2 steps or less)
        if n <= 2:
            return n

        
        # create DP table
        # let dp[i] represent number of ways to reach step i
        # base cases: dp[1] = 1, dp[2] = 2
        # recurrence: dp[i] = dp[i - 1] + dp[i - 2]
        dp = [0] * (n + 1)
        dp[1] = 1
        dp[2] = 2
        for i in range(3, n + 1):
            dp[i] = dp[i - 1] + dp[i - 2]
        

        return dp[-1]
    


        






        

        