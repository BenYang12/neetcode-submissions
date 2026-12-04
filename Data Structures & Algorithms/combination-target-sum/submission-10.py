class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        # backtracking
        # for every num -> include/exclude
        comb = []
        res = []
        def dfs(i, total):
            if total == target:
                res.append(comb.copy())
                return 
            

            if i >= len(nums):
                return
            
            if total > target:
                return
            


            # include nums[i]
            comb.append(nums[i])
            dfs(i, total + nums[i])
            comb.pop()



            # exclude nums[i]
            dfs(i + 1, total)
        
        dfs(0, 0)
        return res
            






        