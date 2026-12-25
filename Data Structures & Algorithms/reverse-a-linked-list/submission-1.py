# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        vals = []

        if head == None:
            return head

        while(head.next):
            vals.append(head.val)
            head = head.next

        final_head = head
        while(vals):
            head.next = ListNode(vals.pop())
            head = head.next
        
        return final_head
        