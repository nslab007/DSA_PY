# Definition for a binary tree node.
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

        
class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:      

        return self.dfs_using_preorder_traversal(p, q)


    def dfs_using_preorder_traversal(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if p is None and q is None:
            return True
        if (p is None and q is not None) or (p is not None and q is None):
            return False
        if p.val != q.val:
            return False

       
        
        is_left_same = self.dfs_using_preorder_traversal(p.left, q.left)
        is_right_same = self.dfs_using_preorder_traversal(p.right, q.right)

        return is_left_same == True and is_right_same == True

        





s = Solution()

# Input: p = [1,2,3], q = [1,2,3]
# Output: true
p = TreeNode(1, TreeNode(2), TreeNode(3))
q = TreeNode(1, TreeNode(2), TreeNode(3))
print("is sama tree = ", s.isSameTree(p, q))


"""
    1   1
  /       \
2           2
"""
# Input: p = [1,2], q = [1,null,2]
# Output: false
p = TreeNode(1, TreeNode(2))
q = TreeNode(1, None, TreeNode(2))
print("is sama tree = ", s.isSameTree(p, q))



# Input: p = [1,2,1], q = [1,1,2]
# Output: false
p = TreeNode(1, TreeNode(2), TreeNode(1))
q = TreeNode(1, TreeNode(1), TreeNode(2))
print("is sama tree = ", s.isSameTree(p, q))