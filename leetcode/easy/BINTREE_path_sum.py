# Definition for a binary tree node.

from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:        
        return self.compute_sum_down(root, 0, targetSum)


    def compute_sum_down(self, node: Optional[TreeNode], current_sum: int, target_sum: int) -> bool:
        if node is None:
            return False
        
        current_sum += node.val
        
        # Can't do this as negative values are taken in account 
        # if targetSum > 0:
        #   if current_sum > target_sum:
        #       return False
        # else:
        #   if current_sum < targetSum
        
        if node.left is None and node.right is None and current_sum == target_sum:
            return True
        
        if self.compute_sum_down(node.left, current_sum, target_sum):
            return True
        
        if self.compute_sum_down(node.right, current_sum, target_sum):
            return True
        
        return False






s = Solution()






root_ = [5,4,8,11,None,13,4,7,2,None,None,None,1]
targetSum = 22
"""
            5
          /   \
         4     8
        /     /  \
      11    13   4
     /  \        / \
    7    2      None  1
"""
# Output: true
# Explanation: The root-to-leaf path with the target sum is shown.
root = TreeNode(5)  # Racine de l'arbre
root.left = TreeNode(4)  # Enfant gauche de 5
root.right = TreeNode(8)  # Enfant droit de 5

root.left.left = TreeNode(11)  # Enfant gauche de 4
root.left.left.left = TreeNode(7)  # Enfant gauche de 11
root.left.left.right = TreeNode(2)  # Enfant droit de 11

root.right.right = TreeNode(13)  # Enfant droit de 8
root.right.right.left = TreeNode(4)  # Enfant gauche de 13
root.right.right.right = TreeNode(1)  # Enfant droit de 13
print("Target sum exists ? ", s.hasPathSum(root=root, targetSum=targetSum))





root_ = [1,2,3]
targetSum = 5
"""
    1
   / \
  2   3
"""
# Output: false
# Explanation: There are two root-to-leaf paths in the tree:
# (1 --> 2): The sum is 3.
# (1 --> 3): The sum is 4.
# There is no root-to-leaf path with sum = 5.
root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
print("Target sum exists ? ", s.hasPathSum(root=root, targetSum=targetSum))





root_ = []
targetSum = 0
# Output: false
# Explanation: Since the tree is empty, there are no root-to-leaf paths.
print("Target sum exists ? ", s.hasPathSum(root=None, targetSum=targetSum))








root_ = [-2, None, -3]
targetSum = -5
"""
    -2
   / \
  N   -3
"""
# Output: false
root = TreeNode(-2)
root.right = TreeNode(-3)
print("Target sum exists ? ", s.hasPathSum(root=root, targetSum=targetSum))