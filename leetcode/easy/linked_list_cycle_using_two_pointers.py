# Definition for singly-linked list.
from typing import Optional


class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        if head is None:
            return False
        
        slow = head
        fast = head.next

        while fast is not None and fast.next is not None:
            if slow == fast:
                return True
            
            slow = slow.next
            fast = fast.next.next
        return False




s = Solution()

# head = [3,2,0,-4], pos = 1
# Output: true
# Explanation: There is a cycle in the linked list, where the tail connects to the 1st node (0-indexed).
# Example 2:
head = ListNode(3)
filler = head
filler.next = ListNode(2)
filler = filler.next
pos = filler
filler.next = ListNode(0)
filler = filler.next
filler.next = ListNode(4)
filler = filler.next
filler.next = pos
print("has cycle in linked list", s.hasCycle(head=head))


# head = [1,2], pos = 0
# Output: true
# Explanation: There is a cycle in the linked list, where the tail connects to the 0th node.
# Example 3:
head = ListNode(1)
filler = head
pos = filler
filler.next = ListNode(2)
filler = filler.next
filler.next = pos
print("has cycle in linked list", s.hasCycle(head=head))


# head = [1], pos = -1
# Output: false
# Explanation: There is no cycle in the linked list.
head = ListNode(1)
print("has cycle in linked list", s.hasCycle(head=head))