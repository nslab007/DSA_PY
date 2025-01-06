# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
from typing import Optional

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if list1 is None:
            return list2
        if list2 is None:
            return list1

        l1_head = list1
        l2_head = list2

        output = None

        if l1_head.val <= l2_head.val:
            output = ListNode(l1_head.val)
            l1_head = l1_head.next
        else:
            output = ListNode(l2_head.val)
            l2_head = l2_head.next

        output_current = output
        while l1_head is not None and l2_head is not None:
            if l1_head.val <= l2_head.val:
                output_current.next = ListNode(l1_head.val)
                l1_head = l1_head.next
            else:
                output_current.next = ListNode(l2_head.val)
                l2_head = l2_head.next
            output_current = output_current.next
            
        while l1_head is not None:
            output_current.next = ListNode(l1_head.val)
            l1_head = l1_head.next
            output_current = output_current.next

        while l2_head is not None:
            output_current.next = ListNode(l2_head.val)
            l2_head = l2_head.next
            output_current = output_current.next        
        
        return output
    
    


    def mergeTwoLists_number_one_leetcode(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        ptr1 = list1
        ptr2 = list2

        dummy = ListNode()
        dummy_ptr = dummy

        while ptr1!= None and ptr2!= None:
            if ptr1.val <= ptr2.val:
                dummy.next = ptr1
                ptr1 = ptr1.next
            else:
                dummy.next = ptr2
                ptr2 = ptr2.next

            dummy = dummy.next

        dummy.next = ptr2 if ptr1 == None else ptr1

        return dummy_ptr.next






s = Solution()

# list1 = [1,2,4], list2 = [1,3,4]
l1 = ListNode(1, ListNode(2, ListNode(4)))
l2 = ListNode(1, ListNode(3, ListNode(4)))
# Output: [1,1,2,3,4,4]
r = s.mergeTwoLists(list1=l1, list2=l2)
while r is not None:
    print(r.val)
    r = r.next





print("----------")

# Example 2:
# Input: list1 = [], list2 = []
# Output: []
r = s.mergeTwoLists(list1=None, list2=None)
while r is not None:
    print(r.val)
    r = r.next







print("----------")
# Example 3:
# Input: list1 = [], list2 = [0]
l2 = ListNode(0, None)
# Output:[0]
r = s.mergeTwoLists(list1=None, list2=l2)
while r is not None:
    print(r.val)
    r = r.next



