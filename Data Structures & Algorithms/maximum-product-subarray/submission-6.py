class Solution:
    # TC: O(n)
    # SC: O(1)
    def maxProduct(self, nums: List[int]) -> int:
        # find contiguous subarray with largest product

        # Input: nums = [2,4,-3,5]
        # Output: 8

        # Brute force:
        # Try every subarray -> O(n^2)


        # Patterns?
        # 1. all positive -> product always increasing
        # 2. all negative -> product alternating
        # at every index, track max and min product ending at this index
        # edge case -> run in to 0 -> reset max/min to 1
        res = max(nums) # 0 -> [-1]
        curMin, curMax = 1, 1

        for n in nums:
            if n == 0:
                curMin, curMax = 1, 1
                continue
            
            tmp = curMax * n
            curMax = max(curMin * n, curMax * n, n) # [-1, 8]
            curMin = min(tmp, curMin * n, n) # [-1, -8]
            res = max(res, curMax)
        return res



        
        