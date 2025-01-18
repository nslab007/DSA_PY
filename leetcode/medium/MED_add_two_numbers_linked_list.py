# Definition for singly-linked list.
from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
        

class Solution:
    """
    This is not a top scorer but not bad
    The algorithm can be refactorized
    """
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        if l1 is None:
            return l2
        if l2 is None:
            return l1

        cur1 = l1
        cur2 = l2

        t = cur1.val + cur2.val
        quotient = t // 10
        remainder = t % 10

        result_head = ListNode(remainder)
        result_cur = result_head

        cur1 = cur1.next
        cur2 = cur2.next

        while cur1 is not None and cur2 is not None:
            t = cur1.val + cur2.val + quotient
            quotient = t // 10
            remainder = t % 10
            
            result_cur.next = ListNode(remainder)
            result_cur = result_cur.next

            cur1 = cur1.next
            cur2 = cur2.next
        
        while cur1 is not None:
            t = cur1.val + quotient
            quotient = t // 10
            remainder = t % 10

            result_cur.next = ListNode(remainder)
            result_cur = result_cur.next

            cur1 = cur1.next

        while cur2 is not None:
            t = cur2.val + quotient
            quotient = t // 10
            remainder = t % 10

            result_cur.next = ListNode(remainder)
            result_cur = result_cur.next

            cur2 = cur2.next

        if quotient > 0:
            result_cur.next = ListNode(quotient)
            
        return result_head
    



    """
    This is a top scorer on leetcode    
    """
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        carry = 0
        current = dummy

        while l1 or l2 or carry:
            val1 = l1.val if l1 else 0
            val2 = l2.val if l2 else 0

            total = val1 + val2 + carry
            carry = total // 10
            digit = total % 10

            current.next = ListNode(digit)
            current = current.next

            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next

        return dummy.next

        




def to_listnode(lst):
    if lst is None or len(lst) == 0:
        return None
    
    head = ListNode(lst[0])
    current = head
    for val in lst[1:]:
        current.next = ListNode(val)
        current = current.next
    return head

def to_list(node):
    if node is None:
        return []
    lst = []
    while node:
        lst.append(node.val)
        node = node.next
    return lst

s = Solution()


l1 = [2,4,3]
l2 = [5,6,4]
# Output: [7,0,8]
# Explanation: 342 + 465 = 807.
listnode_l1 = to_listnode(l1)
listnode_l2 = to_listnode(l2)
print(l1, " + ", l2, " = ", to_list(s.addTwoNumbers(l1=listnode_l1, l2=listnode_l2))) 



l1 = [0]
l2 = [0]
# Output: [0]
listnode_l1 = to_listnode(l1)
listnode_l2 = to_listnode(l2)
print(l1, " + ", l2, " = ", to_list(s.addTwoNumbers(l1=listnode_l1, l2=listnode_l2))) 



l1 = [9,9,9,9,9,9,9]
l2 = [9,9,9,9]
# Output: [8,9,9,9,0,0,0,1]
listnode_l1 = to_listnode(l1)
listnode_l2 = to_listnode(l2)
print(l1, " + ", l2, " = ", to_list(s.addTwoNumbers(l1=listnode_l1, l2=listnode_l2))) 



l1 = []
l2 = [1]
listnode_l1 = to_listnode(l1)
listnode_l2 = to_listnode(l2)
print(l1, " + ", l2, " = ", to_list(s.addTwoNumbers(l1=listnode_l1, l2=listnode_l2))) 


l1 = []
l2 = []
listnode_l1 = to_listnode(l1)
listnode_l2 = to_listnode(l2)
print(l1, " + ", l2, " = ", to_list(s.addTwoNumbers(l1=listnode_l1, l2=listnode_l2))) 