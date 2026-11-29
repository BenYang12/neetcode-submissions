class Solution:
    def rob(self, nums: List[int]) -> int:
        # nums[i] = money ith house has
        # cannot rob two adjacent houses
        # return max amount of money I can rob

        # Bottom up DP aka tabulation
        # let dp[i] = max money I can rob up to house i


        # Input: nums = [1,1,3,3]
        # Output: 4

        # Base case: dp[0], dp[1] = nums[0], max(nums[0], nums[1])
        # For each house, I can rob or skip
        # recurrence: dp[i] = max(cost[i] + dp[i - 2], dp[i - 1])
        # 2 9 _ _ _   

        # edge cases (empty input array, or array size == 1)
        if not nums:
            return 0
        
        if len(nums) == 1:
            return nums[0]

        dp = [0] * len(nums)
        dp[0] = nums[0]
        dp[1] = max(nums[0], nums[1])
        for i in range(2, len(nums)):
            dp[i] = max(dp[i - 1], dp[i - 2] + nums[i])
        

        return dp[-1]




    
        



        