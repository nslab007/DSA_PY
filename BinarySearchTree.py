from typing import TypeVar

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



binarySearchTree = BinarySearchTree()
binarySearchTree.insert(4) 

binarySearchTree.insert(2)
binarySearchTree.insert(1)
binarySearchTree.insert(3)

binarySearchTree.insert(6)
binarySearchTree.insert(5)
binarySearchTree.insert(7)

graph = binarySearchTree.describe()
print(graph)

print('end')
