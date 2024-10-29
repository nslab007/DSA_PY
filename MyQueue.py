from typing import TypeVar, Generic, Optional

from LinkListNode import LinkedListNode

T = TypeVar('T')


class MyQueue(Generic[T]):
    def __init__(self):
        self.___head: Optional[LinkedListNode[T]] = None
        self.___rear: Optional[LinkedListNode[T]] = None
        self.__count: int = 0

    def is_empty(self) -> bool:
        return self.__count == 0

    def offer(self, value: T) -> None:
        new_node = LinkedListNode(value)
        if self.is_empty():
            self.___head = new_node
            self.___rear = new_node
        else:
            self.___rear.next = new_node
            self.___rear = new_node
        self.__count += 1

    def dequeue(self) -> T:
        if self.is_empty():
            return None
        else:
            node_to_return = self.___head
            self.___head = self.___head.next
            if self.__count == 1:
                self.___rear = None
            node_to_return.next = None
            self.__count -= 1
            return node_to_return.value

    def print_(self):
        current = self.___head
        out_text = ""
        while current is not None:
            out_text += " " + str(current.value)
            current = current.next
        print(out_text)
