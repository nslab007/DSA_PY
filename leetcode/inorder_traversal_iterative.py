# Definition for a binary tree node.

from typing import List, Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    """
        TODO : Implement without using recursion nor stack using Threaded Tree concept
    """

    """

    (A) The idea is to push on the Stack all left value until we meet LEFT NULL node.
        (B) If its the case, we visit the parent node
        (C) Then visit the RIGHT node
            Then it continues like at step (A)

    
    This is a runtime top scorer but only 10 % beats on space.    
    """
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        output = list[int]()

        stack = []

        current = root
        # stack.append(current)

        while len(stack) > 0 or current is not None:
            if current is not None:
                stack.append(current)
            if current is not None and current.left is not None:
                current = current.left
                continue
            
            current = stack.pop()
            output.append(current.val)

            if current is not None and current.right is not None:
                current = current.right
            else:
                current = None
            
        return output









s = Solution()

head = TreeNode(1, None, TreeNode(2, TreeNode(3), None))
print("inorder =", s.inorderTraversal(head))