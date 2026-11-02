# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        res=ListNode()
        dummy=res
        carry=0
        while l1 or l2 or carry:
            if l1 and l2:
                s=l1.val+l2.val+carry
                l1=l1.next
                l2=l2.next
            elif l1:
                s=l1.val+carry
                l1=l1.next
            elif l2:
                s=l2.val+carry
                l2=l2.next
            else:
                s=carry
            if s>9:
                value=s%10
                carry=s//10
            else:
                value=s
                carry=0
            res.next=ListNode(value)
            res=res.next
        return dummy.next

           