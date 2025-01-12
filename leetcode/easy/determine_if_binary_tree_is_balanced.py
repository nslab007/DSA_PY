# Definition for a binary tree node.

from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        """
        The intuition is to compare at each node level the height of Left-Right children
        If at some moment the |height(left) - height(right)| > 1 => The tree is not balanced

        Worst case is a completely unbalanced tree where the left side is a 1000 height and right is 1,
            because the algorithm will continue to traverse the whole left subtree
            TC = O(N)
        """

        if root is None: # None is considered self balanced
            return True 
        
        return False if self.is_balanced(root.left, root.right) < 0 else True
        
        

    def is_balanced(self, left_node: Optional[TreeNode], right_node: Optional[TreeNode]) -> int:
        left_height = 0
        if left_node is None:
            left_height = 0
        else:
            left_height = self.is_balanced(left_node=left_node.left, right_node=left_node.right)
            if left_height < 0:
                return -1
            left_height += 1 # + 1 for this current node
        
        right_height = 0
        if right_node is None:
            right_height = 0
        else:
            right_height = self.is_balanced(left_node=right_node.left, right_node=right_node.right)
            if right_height < 0:
                return -1
            right_height += 1 # + 1 for this current node    

        if abs(left_height - right_height) > 1:
            return -1
        
        return max(left_height, right_height)
    




    """
    This is the top scorer version on leetcode

    """
    def isBalanced__top_scorer_on_leetcode(self, root: Optional[TreeNode]) -> bool:
        def height(root: Optional[TreeNode]) -> int:
            """Returns the height of the tree or -1 if it's imbalanced"""
            if root is None:
                return 0
            left_height = height(root.left)
            right_height = height(root.right)
            if left_height == -1 or right_height == -1 or abs(left_height - right_height) > 1:
                return -1
            else:
                return max(left_height, right_height) + 1
        return height(root) != -1




s  = Solution()





root = [3,9,20,None,None,15,7]
root_node = TreeNode(3, 
                     TreeNode(9), 
                     TreeNode(20, 
                              TreeNode(15),
                              TreeNode(7)))
"""
        3
       / \
      9   20
         /  \
        15   7
"""

# Output: true
print("Binary tree is Balanced =", s.isBalanced(root=root_node))







root = [1,2,2,3,3,None,None,4,4]
root_node = TreeNode(1,
                     TreeNode(2,
                              TreeNode(3,
                                       TreeNode(4),
                                       TreeNode(4)),
                              TreeNode(3)),
                     TreeNode(2))
"""
            1
           / \
          2   2
         / \
        3   3
       / \
      4   4
"""
# Output: false
print("Binary tree is Balanced =", s.isBalanced(root=root_node))







root = []
root_node = None
# Output: true
print("Binary tree is Balanced =", s.isBalanced(root=root_node))







root = [1,2,2,3,None,None,3,4,None,None,4]
root_node = TreeNode(1,
                     TreeNode(2,
                              TreeNode(3,
                                       TreeNode(4),
                                       None),
                              None),
                     TreeNode(2,
                              None,
                              TreeNode(3,
                                       None, 
                                       TreeNode(4))))
"""
            1
           / \
          2   2
         /     \
        3       3
       /         \
      4           4

    output = False
"""
print("Binary tree is Balanced =", s.isBalanced(root=root_node))

