class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        # array nums of integers, contains duplicates -> return all subsets


        # backtracking -> include/exclude
        # TC: O(n * 2^n)
        # SC: O(n)


        nums.sort()


        subset = []
        res = []
        def dfs(i):
            if i >= len(nums):
                res.append(subset.copy())
                return 
            

            # include nums[i]
            subset.append(nums[i])
            dfs(i + 1)
            subset.pop()


            # exclude nums[i]
            while i + 1 < len(nums) and nums[i + 1] == nums[i]:
                i += 1
        
            dfs(i + 1)
        dfs(0)
        return res
            


            
        