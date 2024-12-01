from typing import TypeVar, Generic, Optional

# Define a type variable
T = TypeVar('T')


class LinkedListNode(Generic[T]):
    def __init__(self, value: T, next_node: Optional["LinkedListNode"] = None):
        self.value = value
        self.next = next_node
        

    def add_(self, value: T):
        new_node = LinkedListNode[int](value)
        if self is None:
            print("im none")
        if self.next is None:
            self.next = new_node
            return
        
        temp = self
        while(temp.next is not None):
            temp = temp.next
        temp.next = new_node
