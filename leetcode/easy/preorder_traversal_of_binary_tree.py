# Definition for a binary tree node.
from typing import List, Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
        
class Solution:

    """
    top scorer on leetcode
    """
    def preorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        if root is None:
            return []
        output = []
        stack = []
        stack.append(root)
        while len(stack) > 0:
            top = stack.pop()
            output.append(top.val)
            if top.right is not None:
                stack.append(top.right)
            if top.left is not None:
                stack.append(top.left)

        return output








s = Solution()



# Input: root = [1,null,2,3]
# Output: [1,2,3]
head = TreeNode(1,
                None, TreeNode(2, 
                               TreeNode(3)))
print("preorder iterative = ", s.preorderTraversal(head))



# Input: root = [1,2,3,4,5,null,8,null,null,6,7,9]
# Output: [1,2,4,5,6,7,3,8,9]
head = TreeNode(1,
                TreeNode(2, 
                         TreeNode(4), 
                         TreeNode(5, 
                                  TreeNode(6), 
                                  TreeNode(7))), 
                TreeNode(3,
                         None,
                         TreeNode(8,
                                  TreeNode(9))))
print("preorder iterative = ", s.preorderTraversal(head))




# Input: root = []
# Output: []
head = None
print("preorder iterative = ", s.preorderTraversal(head))




# Input: root = [1]
# Output: [1]
head = TreeNode(1)
print("preorder iterative = ", s.preorderTraversal(head))
