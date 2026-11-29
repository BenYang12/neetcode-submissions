class Solution:
    def rob(self, nums: List[int]) -> int:
        # Input: nums = [1,1,3,3]
        # Output: 4

        if not nums:
            return 0
        
        if len(nums) == 1:
            return nums[0]

        
        # 1 1 _ _ 
        dp = [nums[0], max(nums[0], nums[1])]
        for i in range(2, len(nums)):
            tmp = dp[1]
            dp[1] = max(dp[0] + nums[i], dp[1])
            dp[0] = tmp
        
        return dp[-1]

        