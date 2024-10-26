from typing import TypeVar, Generic, Optional

# Define a type variable
T = TypeVar('T')


class LinkedListNode(Generic[T]):
    def __init__(self, value: T, next_node: Optional["LinkedListNode"] = None):
        self.value = value
        self.next = next_node
