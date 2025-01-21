# Definition for singly-linked list.
from typing import Optional


class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None

class Solution:
    """Non performer solution
    
    1. Close the loop => plug the end of the list 1 to the beginning of the list 2
    2. Store the tail of the list 1
    3. Use Floyd algorithm to detect loop 
        3.b. Again, find the node loop input position
        3.c. This input position is the position of the intersection
    4. Break the loop by setting the Store.next to None
    """
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> ListNode:
        # Step 1: Calculate lengths of both lists
        def getLength(head):
            length = 0
            while head:
                length += 1
                head = head.next
            return length
        
        lenA, lenB = getLength(headA), getLength(headB)
        
        # Step 2: Align the starting points
        # Advance the pointer of the longer list by the difference in lengths
        while lenA > lenB:
            headA = headA.next
            lenA -= 1
        while lenB > lenA:
            headB = headB.next
            lenB -= 1
        
        # Step 3: Traverse both lists together to find the intersection
        while headA and headB:
            if headA == headB:  # Found the intersection
                return headA
            headA = headA.next
            headB = headB.next
        
        # If no intersection
        return None




    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        if headA is None or headB is None:
            return None
        if headA == headB:
            return headA
        
        lA = headA
        lB = headB
        lBloop = lB
        """go to one of the linked lists last node"""
        while lA.next is not None:
            lA = lA.next

        """Check if somewhere the head of the first list is the next of the tail of the second"""
        while lBloop is not None:
            if lBloop.next == headA:
                return headA
            lBloop = lBloop.next
        store = lA
        lA.next = lB

        fast = headA
        slow = headA

        """Floyds loop detection"""

        """ THE COMPARISON HERE IS DONE PER REFERENCE BUT NOT THE VALUE"""

        while fast is not None :
            if fast == slow and slow != headA:
                break
            fast = fast.next
            if fast is None:
                store.next = None
                return None
            fast = fast.next
            slow = slow.next

        """Fast is None ? so there's no loop => No intersection"""
        if fast is None:
            store.next = None
            return None
        
        """Find wich node is the start of the loop"""
        slow = headA
        while slow != fast:
            fast = fast.next
            slow = slow.next

        """reset the looop to it's original form"""
        store.next = None
        return slow
    


    """This is the top 1 on leetcode implementation"""
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> ListNode:
        # Step 1: Calculate lengths of both lists
        def getLength(head):
            length = 0
            while head:
                length += 1
                head = head.next
            return length
        
        lenA, lenB = getLength(headA), getLength(headB)
        
        # Step 2: Align the starting points
        # Advance the pointer of the longer list by the difference in lengths
        while lenA > lenB:
            headA = headA.next
            lenA -= 1
        while lenB > lenA:
            headB = headB.next
            lenB -= 1
        
        # Step 3: Traverse both lists together to find the intersection
        while headA and headB:
            if headA == headB:  # Found the intersection
                return headA
            headA = headA.next
            headB = headB.next
        
        # If no intersection
        return None






s = Solution()





# Input: intersectVal = 8, listA = [4,1,8,4,5], listB = [5,6,1,8,4,5], skipA = 2, skipB = 3
# Output: Intersected at '8'
# Explanation: The intersected node's value is 8 (note that this must not be 0 if the two lists intersect).
# From the head of A, it reads as [4,1,8,4,5]. From the head of B, it reads as [5,6,1,8,4,5]. 
# There are 2 nodes before the intersected node in A; There are 3 nodes before the intersected node in B.
# - Note that the intersected node's value is not 1 because the nodes with value 1 in A and B (
#     2nd node in A and 3rd node in B) are different node references. In other words, 
# they point to two different locations in memory, while the nodes with value 8 in A and B (
#     3rd node in A and 4th node in B) point to the same location in memory.
intersectVal = 8
listA = [4,1,   8,4,5],
listB = [5,6,1,   8,4,5]


l8 = ListNode(8)
l4 = ListNode(4)
l5 = ListNode(5)
l8.next = l4
l4.next = l5


l4_ = ListNode(4)
l1 = ListNode(1)
l4_.next = l1
l1.next = l8


l5_= ListNode(5)
l6_ = ListNode(6)
l1_ = ListNode(1)
l5_.next = l6_
l6_.next = l1_
l1_.next = l8

print("Position value of the intersection = ", s.getIntersectionNode(l4_, l5_))







# Input: intersectVal = 2, listA = [1,9,1,2,4], listB = [3,2,4], skipA = 3, skipB = 1
# Output: Intersected at '2'
# Explanation: The intersected node's value is 2 (note that this must not be 0 if the two lists intersect).
# From the head of A, it reads as [1,9,1,2,4]. From the head of B, it reads as [3,2,4]. 
# There are 3 nodes before the intersected node in A; There are 1 node before the intersected node in B.

intersectVal = 2
listA = [1,9,1,   2,4]
listB = [3,    2,4]

l2t = ListNode(2)
l4t = ListNode(4)
l2t.next = l4t


l1h = ListNode(1)
l9h = ListNode(9)
l1h2 = ListNode(1)
l1h.next = l9h
l9h.next = l1h2
l1h2.next = l2t

l3h = ListNode(3)
l3h.next = l2t
print("Position value of the intersection = ", s.getIntersectionNode(l1h, l3h))






# Input: intersectVal = 0, listA = [2,6,4], listB = [1,5], skipA = 3, skipB = 2
# Output: No intersection
# Explanation: From the head of A, it reads as [2,6,4]. From the head of B, 
# it reads as [1,5]. Since the two lists do not intersect, intersectVal must be 0, 
# while skipA and skipB can be arbitrary values.
# Explanation: The two lists do not intersect, so return null.
intersectVal = 0
listA = [2,6,4]
listB = [1,5]

ln2 = ListNode(2)
ln6 = ListNode(6)
ln4 = ListNode(4)
ln2.next = ln6
ln6.next = ln4


ln1 = ListNode(1)
ln5 = ListNode(5)
ln1.next = ln5
print("Position value of the intersection = ", s.getIntersectionNode(ln2, ln1))






# ---------

intersectVal = 0
listA = [2,6,4]
listB = [1,5]

ln2 = ListNode(2)
ln6 = ListNode(6)
ln4 = ListNode(4)
ln2.next = ln6
ln6.next = ln4


ln1 = ListNode(1)
print("Position value of the intersection = ", s.getIntersectionNode(ln2, ln1))


"""-------------------------------"""


ll1 = ListNode(1)
ll2 = ll1

print("Position value of the intersection = ", s.getIntersectionNode(ll1, ll2))



"""--------------------------------"""


ll1 = ListNode(1)
ll2 = ll1

print("Position value of the intersection = ", s.getIntersectionNode(ll1, ll2))



"""--------------------------------"""

ll2_ = ListNode(2)
ll3_ = ListNode(3)
ll2_.next = ll3_

print("Position value of the intersection = ", s.getIntersectionNode(ll3_, ll2_))





