# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # Edge Case: Empty Tree
        if (p is None or q is None):
            return p == q

        l_val = False
        r_val = False
        this_val = p.val == q.val

        # Single child 
        if ((p.left is None and not q.left is None) or (p.right is None and not q.right is None)):
            return False

        # Left exists
        if (not p.left is None and not q.left is None):
            l_val = self.isSameTree(p.left, q.left)
        else:
            l_val = True
        
        
        # Right exists
        if (not p.right is None or not q.right is None):
            r_val = self.isSameTree(p.right, q.right)
        else:
            r_val = True
        
        return l_val and r_val and this_val