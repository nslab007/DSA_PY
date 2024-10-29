import sys
from typing import TypeVar, Generic, Optional
from MyQueue import MyQueue

# Define a type variable
T = TypeVar('T')


class TreeNode(Generic[T]):
    def __init__(self, value: T, left: Optional["TreeNode"], right: Optional["TreeNode"]):
        self.value = value
        self.left = left
        self.right = right


"""
           1
         /   \
       2       3
      / \     / \
     4   5   6   7
    /             \
   8               9
                    \
                     10
                      \
                       11
"""


class BinaryTree():

    def __init__(self):
        self.___root: TreeNode[int] = None

    def initialize_data(self):
        node1 = TreeNode(1, None, None)
        node2 = TreeNode(2, None, None)
        node3 = TreeNode(3, None, None)
        node4 = TreeNode(4, None, None)
        node5 = TreeNode(5, None, None)
        node6 = TreeNode(6, None, None)
        node7 = TreeNode(7, None, None)
        node8 = TreeNode(8, None, None)
        node9 = TreeNode(9, None, None)
        node10 = TreeNode(10, None, None)
        node11 = TreeNode(11, None, None)

        node1.left = node2
        node1.right = node3

        node2.left = node4
        node2.right = node5

        node3.left = node6
        node3.right = node7

        node4.left = node8

        node7.right = node9
        node9.right = node10
        node10.right = node11
        self.___root = node1

    def n_th_level_traversal(self) -> None:
        if self.___root is None:
            print("Empty tree")
            return

        queue = MyQueue[TreeNode]()
        out_text = ""
        queue.offer(self.___root)
        while not queue.is_empty():
            current = queue.dequeue()
            out_text += " " + str(current.value)
            if current.left is not None:
                queue.offer(current.left)
            if current.right is not None:
                queue.offer(current.right)
        print(" n_th_level_traversal : " + out_text)

    def find_max_from_tree(self, current: TreeNode[int]) -> int:
        max_ = -sys.maxsize
        if current is None:
            return max_

        if current.value > max_:
            max_ = current.value
        left = self.find_max_from_tree(current.left)
        if max_ < left:
            max_ = left
        right = self.find_max_from_tree(current.right)
        if max_ < right:
            max_ = right
        return max_

    def run_find_max(self):
        max_ = self.find_max_from_tree(self.___root)
        print(" Max recursive : " + str(max_))


binaryTree = BinaryTree()
binaryTree.initialize_data()
binaryTree.n_th_level_traversal()
binaryTree.run_find_max()