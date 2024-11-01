import sys
from typing import Optional, TypeVar

from TreeNode import TreeNode

T = TypeVar('T')

"""
           4
         /   \
       2       6
      / \     / \
     1   3   5   7
"""

class BinarySearchTree():
    def __init__(self) -> None:
        super().__init__()
        self.___root: TreeNode[int] = None


    def describe(self):
        if self.___root is None:
            return None
        else:
            graph = self.___root.describe()
            return graph
        

    # public
    def insert(self, value: int) -> None:
        if self.___root is None:
            self.___root = TreeNode[int](value, None, None)
            return
        self.___root = self.__insert(self.___root, value)


    # private
    def __insert(self, root: TreeNode, value: int) -> TreeNode:
        if root is None:
            root = TreeNode[int](value, None, None)
        else:
            if root.value > value:
                root.left = self.__insert(root.left, value)
            else:
                root.right = self.__insert(root.right, value)

        return root


    def validate(self) -> bool:
        return self.___validate(self.___root, -sys.maxsize, sys.maxsize)


    def ___validate(self, root: TreeNode, lowLimit: int, highLimit: int) -> bool: 
        if root is None:
            return True

        is_current_valid = root.value > lowLimit and root.value < highLimit
        if is_current_valid == False:
            return False;

        is_left_valid = self.___validate(root.left, lowLimit, root.value)
        if is_left_valid == False:
            return False

        is_right_valid = self.___validate(root.right, root.value, highLimit)
        if is_right_valid == False:
            return False

        return True
    
    def corruptBst(self):
        """ Corrup BST : replace node 1 value by 20 """
        self.___root.left.right.value = 30





""" 
In order to use Debug Visualizer, 
just paste in the parameter input the following command
    =>      binarySearchTree.describe()     
"""

binarySearchTree = BinarySearchTree()



# Root
binarySearchTree.insert(4) 
# Lv 1
binarySearchTree.insert(2)
binarySearchTree.insert(6)

# Lv2
binarySearchTree.insert(1)
binarySearchTree.insert(3)
binarySearchTree.insert(5)
binarySearchTree.insert(7)


is_bst_valid = binarySearchTree.validate()


binarySearchTree.corruptBst()


is_bst_valid = binarySearchTree.validate()


print('end')

