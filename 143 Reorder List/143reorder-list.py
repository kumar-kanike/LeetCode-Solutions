# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:

    def rev(self, head: ListNode) -> ListNode:
        prev = None
        cur = head

        while cur:
            next_temp = cur.next
            cur.next = prev
            prev = cur
            cur = next_temp

        return prev

    def reorderList(self, head: Optional[ListNode]) -> None:

        if not head or not head.next:
            return

        # Step 1: Find middle
        slow, fast = head, head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # Step 2: Reverse second half
        second = self.rev(slow.next)
        slow.next = None

        # Step 3: Merge
        first = head

        while second:

            temp1 = first.next
            temp2 = second.next

            first.next = second
            second.next = temp1

            first = temp1
            second = temp2