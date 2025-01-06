# Definition for singly-linked list.
from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
        
class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head is None or head.next is None:
            return head
        
        slow = head
        fast = head.next

        while fast is not None:
            if slow.val != fast.val:
                slow.next = fast
                slow = slow.next
            fast = fast.next
        slow.next = None

        return head





def print_(head: Optional[ListNode]) -> None:
    s = ""
    while head is not None:
        s += str(head.val) + " "
        head = head.next
    print(s)


s = Solution()
head = ListNode(1, ListNode(1, ListNode(2)))
filtered = s.deleteDuplicates(head=head)
print_(head)


head = ListNode(1, ListNode(1, ListNode(2, ListNode(3, ListNode(3, None)))))
filtered = s.deleteDuplicates(head=head)
print_(head)

