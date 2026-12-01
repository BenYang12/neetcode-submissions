# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        # check if subroot is in root
        # input constraints/edge cases -> null subRoot/root possible

        # DFS 
        # recursively check every node in root and subroot
        # if a node is same in structure and value to subroot -> check if same tree -> recursive    
        # helper function needed 
        # TC: O(n * m)
        # SC: O(n + m)

        # recursive contract: return boolean
        # base case(s)
        if not subRoot:
            return True

        if not root:
            return False
        
        if self.sameTree(root, subRoot):
            return True
        
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)
    
    def sameTree(self, p, q):
        # contract: return boolean
        # base case(s):
        if not p and not q:
            return True
        
        if not p or not q:
            return False
        
        if p.val != q.val:
            return False
        
        return self.sameTree(p.left, q.left) and self.sameTree(p.right, q.right)
        




        





        