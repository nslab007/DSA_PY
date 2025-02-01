# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
from typing import Optional

def print_list_node(head: Optional[ListNode]) -> None:
    output = ""
    while head is not None:
        output += str(head.val) + " "
        head = head.next
    return output


class Solution:
    """
    This is a leetcode topscorer.


    The idea is to use 2 pointers (and the head, so 3 pointers).

    2 pointers : previous and current, previous.next = current
    
    """
    def removeElements(self, head: Optional[ListNode], val: int) -> Optional[ListNode]:

        while head is not None and head.val == val:
            head = head.next
        
        if head is None:
            return None

        previous = head
        current = previous.next
        while current is not None:
            if current.val == val:
                current = current.next
                previous.next = current
            else:
                previous = current
                current = current.next

        return head







s = Solution()




head = [1,2,6,3,4,5,6]
val = 6
# Output: [1,2,3,4,5]
list_node = ListNode(1, 
                     ListNode(2,
                              ListNode(6,
                                       ListNode(3,
                                                ListNode(4,
                                                         ListNode(5,
                                                                  ListNode(6)))))))


print(head, " without ", val, " is ", print_list_node(s.removeElements(head=list_node, val=val)))



head = [] 
val = 1
# Output: []
list_node = None
print(head, " without ", val, " is ", print_list_node(s.removeElements(head=list_node, val=val)))





head = [7,7,7,7]
val = 7
# Output: []
list_node = ListNode(7, 
                     ListNode(7, 
                              ListNode(7, 
                                       ListNode(7))))
print(head, " without ", val, " is ", print_list_node(s.removeElements(head=list_node, val=val)))





