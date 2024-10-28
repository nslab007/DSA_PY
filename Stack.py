from typing import TypeVar, Generic, Optional
from LinkListNode import LinkedListNode
T = TypeVar('T')


class Stack(Generic[T]):
    def __init__(self):
        self.___head: Optional[LinkedListNode[T]] = None
        self.count = 0

    def is_empty(self):
        if self.count > 0:
            return False
        else:
            return True

    def push(self, value: T):
        new_node = LinkedListNode(value, self.___head)
        self.___head = new_node
        self.count += 1

    def pop(self):
        if self.is_empty():
            raise Exception("Empty stack exception")
        top = self.___head
        self.___head = self.___head.next
        self.count -= 1
        return top.value

    def poll(self):
        if self.is_empty():
            return None
        top = self.___head
        self.___head = self.___head.next
        self.count -= 1
        return top.value

    def peek(self):
        if self.is_empty():
            raise Exception("Empty stack exception")
        return self.___head.value

    def print_(self):
        current = self.___head
        out_text = ""
        while current is not None:
            out_text += " " + str(current.value)
            current = current.next
        print(out_text)
