# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        # given root of binary tree -> return number of nodes that are max in path from root
    
        # Brute force: for every single node -> check if any ancestors are greater
        # TC: O(n^2)


        # Optimization -> DFS (pass in max_value seen so far)
        def dfs(node, maxVal):
            # contract -> return number of good nodes
            if not node:
                return 0
            
            res = 1 if node.val >= maxVal else 0
            maxVal = max(maxVal, node.val)


            # recursive leap of faith -> assume they work, return number of good nodes
            res += dfs(node.left, maxVal)
            res += dfs(node.right, maxVal)


            return res
        return dfs(root, root.val)

            
          






        