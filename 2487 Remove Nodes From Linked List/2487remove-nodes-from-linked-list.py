class Solution:
    def removeNodes(self, head: Optional[ListNode]) -> Optional[ListNode]:
        stack = []
        cur = head

        while cur:
            while stack and stack[-1].val < cur.val:
                stack.pop()
            stack.append(cur)
            cur = cur.next

        dummy = ListNode(0)
        tail = dummy

        for node in stack:
            tail.next = node
            tail = tail.next

        tail.next = None
        return dummy.next