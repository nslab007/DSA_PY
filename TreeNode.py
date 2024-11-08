import json
from typing import TypeVar, Generic, Optional
from tools import TreeNodeDescriber
# Define a type variable
T = TypeVar('T')


class TreeNode(Generic[T]):
    def __init__(self, value: T, left: Optional["TreeNode"], right: Optional["TreeNode"]):
        self.value = value
        self.left = left
        self.right = right  

    """
    Describe will produce json  used by Debug Visualizer
    """
    def describe(self) -> str: 
        return TreeNodeDescriber.describe(self)

    