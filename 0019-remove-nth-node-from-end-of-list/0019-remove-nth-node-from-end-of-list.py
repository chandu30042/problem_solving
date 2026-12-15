# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        f = head
        s = head 
        for i in range(n):
            f = f.next
        if(f==None):
            return head.next    
        while(f.next!=None):
            f= f.next
            s = s.next
        s.next = s.next.next
        return head  