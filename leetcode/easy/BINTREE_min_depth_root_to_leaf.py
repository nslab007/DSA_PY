
# Definition for a binary tree node.
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
        
class Solution:
    """
    Algorithm based on height of binary tree, but instead of taking max we will take min


    /! this is not an optimal solution
    """
    def minDepth(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0

        return self.compute_way_down(root=root, parent_depth=0) # pass 0 as parent depth as the calcul will be done in the next call



    def compute_way_down(self, root: Optional[TreeNode], parent_depth: int) -> int:
        if root is None:
            return parent_depth
        
        if root.left is None and root.right is None: # leaf => we return the count
            return parent_depth + 1

        if root.left is None: # if the left is none we compute only right node
            return self.compute_way_down(root=root.right, parent_depth=parent_depth + 1)
        elif root.right is None:   # if the right is none we compute only left node
            return self.compute_way_down(root=root.left, parent_depth=parent_depth + 1)
        else: # or we take the min of left or right
            return min(
                self.compute_way_down(root=root.left, parent_depth=parent_depth + 1), 
                self.compute_way_down(root=root.right, parent_depth=parent_depth + 1))





    def minDepth_top_scorer_on_leetcode(self, root: Optional[TreeNode]) -> int:
        q=[]
        
        if root==None: return 0
        q.append([root,1])
        while(len(q)!=0):
            f=q[0]
            q.pop(0)
            if f[0].right==None and f[0].left==None:
                return f[1]
            else:
                if f[0].left:
                    q.append([f[0].left,f[1]+1])
                if f[0].right:
                    q.append([f[0].right,f[1]+1])
                

        



s =  Solution()



root = [3,9,20,None,None,15,7]
# Output: 2
"""
        3
       / \
      9  20
     / \  / \
    N   N  15  7
               / \
              N   N
"""
root_node = TreeNode(3)
root_node.left = TreeNode(9)
root_node.right = TreeNode(20)
root_node.right.left = TreeNode(15)
root_node.right.right = TreeNode(7)
print("min height = ", s.minDepth(root_node))




root = [2,None,3,None,4,None,5,None,6]
# Output: 5
"""
      2
     /  \
    N    3
         /  \
        N    4
             /  \
            N    5
                 /  \
                N    6
                     /  \
                    N    N
"""
root_node = TreeNode(2)
root_node.right = TreeNode(3)
root_node.right.right = TreeNode(4)
root_node.right.right.right = TreeNode(5)
root_node.right.right.right.right = TreeNode(6)
print("min height = ", s.minDepth(root_node))
