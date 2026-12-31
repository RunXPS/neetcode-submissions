# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # Leaf reached ==> both must be empty
        if (p is None or q is None):
            return p == q
        
        l_val = True
        r_val = True
        this_val = p.val == q.val
        
        # Left exists
        if (not p.left is None or not q.left is None):
            l_val = self.isSameTree(p.left, q.left)
        
        # Right exists
        if (not p.right is None or not q.right is None):
            r_val = self.isSameTree(p.right, q.right)
        
        return l_val and r_val and this_val