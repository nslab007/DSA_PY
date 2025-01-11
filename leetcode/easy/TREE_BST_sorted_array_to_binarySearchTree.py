# Definition for a binary tree node.
from typing import List, Optional
from queue import Queue

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
        
class Solution:
    
    """
    Non optimized code
    Bad ranking on leetcode 
    """
    def sortedArrayToBST(self, nums: List[int]) -> Optional[TreeNode]:        
        return self.subset_to_BST(nums, 0, len(nums) - 1)
        

    def subset_to_BST(self, nums: List[int], min: int, max: int) -> Optional[TreeNode]:
        
        if max < min:
            return None        
        
        if max == min:
            return TreeNode(nums[min])
        
        mid_pos= min + (max - min) // 2

        left = self.subset_to_BST(nums, min, mid_pos - 1)
        right = self.subset_to_BST(nums, mid_pos + 1, max)

        """
        return directly the head without assigning it like 
        head = TreeNode(nums[mid_pos], left=left, right=right) to avoid memory allocation
        """
        return TreeNode(nums[mid_pos], left=left, right=right) 
        





    """
    
    
    Top performer code on leetcode 
    
    """
    def sortedArrayToBST(self, nums: List[int]) -> Optional[TreeNode]:
        def dfs(l, r, nums):
            mid = (l + r) // 2
            cur = TreeNode(nums[mid])
            if l < mid:
                cur.left = dfs(l, mid - 1, nums)
            if mid < r:
                cur.right = dfs(mid + 1, r, nums)
            return cur
        
        return dfs(0, len(nums) - 1, nums)







        

        pass



def flatten_tree_using_level_order_traversal_with_NONE_consideration(head: TreeNode) -> List[int]:
    output = []
    q = Queue() # Use python prebuild queue
    q.put(head)

    while q.empty() == False:
        current = q.get()
        
        if current is None:
            output.append(None)
            continue
        
        output.append(current.val)

        q.put(current.left)
        q.put(current.right)
    return output




s = Solution()


nums = [-10,-3,0,5,9]
# Output: [0,-3,9,-10,null,5]
# Explanation: [0,-10,5,null,-3,null,9] is also accepted:



print("After transformation to BST we got ", 
      flatten_tree_using_level_order_traversal_with_NONE_consideration(s.sortedArrayToBST(nums=nums)))


nums = [1,3]
s.sortedArrayToBST(nums=nums)
# Output: [3,1]
# Explanation: [1,null,3] and [3,1] are both height-balanced BSTs.
print("After transformation to BST we got ", 
      flatten_tree_using_level_order_traversal_with_NONE_consideration(s.sortedArrayToBST(nums=nums)))
