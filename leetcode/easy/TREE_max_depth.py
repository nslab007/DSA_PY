# Definition for a binary tree node.
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


"""

Use DFS (deep first search => Preorder traversal), return 0 if the node is null or return the max of the children
nodes length and + 1 (+1 for the current node) 

"""
        
class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        return self.get_max_depth(node=root)

    def get_max_depth(self, node: Optional[TreeNode]) -> bool:
        if node is None:
            return 0
        
        left_node_length = self.get_max_depth(node=node.left)
        right_node_length = self.get_max_depth(node=node.right)


        return left_node_length + 1 if left_node_length > right_node_length else right_node_length + 1
        # or just return max(left_node_length, right_node_length)





s = Solution()

"""
Input: root = [3,9,20,null,null,15,7] => this flat representation looks like binary heap
Output: 3

        3
       / \
      9   20
         /  \
        15   7
"""
root = TreeNode(3)
root.left = TreeNode(9)
root.right = TreeNode(20)
root.right.left = TreeNode(15)
root.right.right = TreeNode(7)

print("max depth = ", s.maxDepth(root=root))





"""
Input: root = [1,null,2]
Output: 2

    1
     \
      2
"""
root = TreeNode(1)
root.right = TreeNode(2)

print("max depth = ", s.maxDepth(root=root))
