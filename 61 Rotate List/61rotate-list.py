# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        def getlength(node):
            length=0
            while node:
                length+=1
                node=node.next
            return length
        def rev(node):
            cur=node
            prev=None
            while cur:
                nxt=cur.next
                cur.next=prev
                prev=cur
                cur=nxt
            return prev
        n=getlength(head)
        if n==0:
            return head
        k=k%n
        if k==0:
            return head
        dummy=ListNode(0)
        dummy=head
        if n==0:
            return head
        prev=None
        cur=rev(head)
        #print(cur)
        for _ in range(k):
            nxt=cur.next
            cur.next=prev
            prev=cur
            cur=nxt
        cur=rev(cur)
        temp=prev
        while temp.next:
            temp=temp.next
            
        temp.next=cur
        return prev
        
    