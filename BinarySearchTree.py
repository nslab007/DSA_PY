from typing import TypeVar, Generic, Optional

from Tree import TreeNode

T = TypeVar('T')

class BinarySearchTree():
    def __init__(self) -> None:
        super().__init__()
        self.___root: TreeNode[int] = None
