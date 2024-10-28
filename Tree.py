from typing import TypeVar, Generic, Optional

# Define a type variable
T = TypeVar('T')


class TreeNode(Generic[T]):
    def __init__(self, value: T, left: Optional["TreeNode"], right: Optional["TreeNode"]):
        self.value = value
        self.left = left
        self.right = right


class BinaryTree():
    @staticmethod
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


    def n_th_level_traversal(self):

        return 1

