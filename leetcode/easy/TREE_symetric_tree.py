# Definition for a binary tree node.
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


"""

This implementation is almost the same as is same tree, but here we compare left with right
"""
        
class Solution:
    def isSymmetric(self, root: Optional[TreeNode]) -> bool:        
        return self.dfs_using_preorder_traversal(root.left, root.right)


    def dfs_using_preorder_traversal(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if p is None and q is None:
            return True
        if (p is None and q is not None) or (p is not None and q is None):
            return False
        if p.val != q.val:
            return False       
        
        is_exterior_symetric = self.dfs_using_preorder_traversal(p.left, q.right)
        is_interior_symetric = self.dfs_using_preorder_traversal(p.right, q.left)

        return is_exterior_symetric == True and is_interior_symetric == True

        





s = Solution()

"""
        1
       / \
      2   2
     / \ / \
    3  4 4  3
"""
root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(2)
root.left.left = TreeNode(3)
root.left.right = TreeNode(4)
root.right.left = TreeNode(4)
root.right.right = TreeNode(3)

print("is symetric tree around the center = ", s.isSymmetric(root=root))





"""
        1
       / \
      2   2
       \   \
        3   3
"""
root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(2)
root.left.right = TreeNode(3)
root.right.right = TreeNode(3)

print("is symetric tree around the center = ", s.isSymmetric(root=root))