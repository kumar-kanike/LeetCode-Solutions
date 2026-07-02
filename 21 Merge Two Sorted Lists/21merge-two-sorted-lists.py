# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if not list1 and not list2:
            return list1
        if list1 and not list2:
            return list1
        if not list1 and list2:
            return list2
        dummy=ListNode(0)
        ans=dummy
        curr1=list1
        curr2=list2
        while curr1 and curr2:
            if curr1.val<curr2.val:
                ans.next=curr1
                ans=ans.next
                curr1=curr1.next
            elif curr1.val==curr2.val:
                ans.next=curr1
                ans=ans.next
                curr1=curr1.next

                ans.next=curr2
                ans=ans.next
                curr2=curr2.next

            else:
                ans.next=curr2
                ans=ans.next
                curr2=curr2.next
        
        if curr1:
            ans.next=curr1
        if curr2:
            ans.next=curr2
        return dummy.next
        """
        dummy = ListNode(0)
        ans = dummy
        curr1, curr2 = list1, list2

        while curr1 and curr2:
            if curr1.val < curr2.val:
                ans.next = curr1
                ans = ans.next
                curr1 = curr1.next
            elif curr1.val == curr2.val:
                ans.next = curr1
                ans = ans.next
                curr1 = curr1.next

                ans.next = curr2
                ans = ans.next
                curr2 = curr2.next
            else:
                ans.next = curr2
                ans = ans.next
                curr2 = curr2.next

        # 🔹 Attach whichever list still has nodes left
        if curr1:
            ans.next = curr1
        if curr2:
            ans.next = curr2

        return dummy.next
        """

        
        
        
    
            

