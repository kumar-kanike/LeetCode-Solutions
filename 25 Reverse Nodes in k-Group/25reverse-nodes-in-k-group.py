# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        def reverse(head,k):
            prev=None
            cur=head
            while k>0:
                nxt=cur.next
                cur.next=prev
                prev=cur
                cur=nxt
                k-=1
            return prev
        def getlength(node):
            length=0
            while node:
                length+=1
                node=node.next
            return length
        length=getlength(head)
        dummy=ListNode(0)
        dummy.next=head
        prev_group_end=dummy
        while length>=k:
            group_start=prev_group_end.next
            group_end=group_start
            for _ in range(k-1):
                group_end=group_end.next
            next_group_start=group_end.next
            group_end.next=None
            prev_group_end.next=reverse(group_start,k)
            group_start.next=next_group_start
            prev_group_end=group_start
            length -=k
        return dummy.next