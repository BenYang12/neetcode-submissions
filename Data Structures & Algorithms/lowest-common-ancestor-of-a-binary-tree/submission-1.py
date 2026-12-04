# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        # binary tree -> return LCA (node)
        # Can't use iterative approach -> NOT BST 

        # TC: O(n)
        # SC: O(h)


        # Traverse the tree (DFS) and track whether each subtree contains p, q, or both
        # first node where we find both targets in its subtree is the LCA


        # Contract: return LCA
        if not root:
            return None
        
        if root == p or root == q:
            return root


        # recursive leap of faith
        left = self.lowestCommonAncestor(root.left, p, q)
        right = self.lowestCommonAncestor(root.right, p, q)

        if left and right:
            return root
        

        return left if left else right


            
           







        