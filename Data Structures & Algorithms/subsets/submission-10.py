class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        # nums = [1, 2, 3] -> return all subsets
        # no duplicate subsets, return solution in any order
        
        # for every number, include it or exclude it (decision tree)
        # backtracking 
        # binary decision at each level -> TC: O(2^n), SC: O(n)
        res = []
        subset = []

        def dfs(i):
            if i >= len(nums):
                res.append(subset.copy())
                return 
            

            # include nums[i]
            subset.append(nums[i])
            dfs(i + 1)
            subset.pop()


            # exclude nums[i]
            dfs(i + 1)
        
        dfs(0)
        return res



        





        