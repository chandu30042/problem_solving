# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        slow=fast=head
        met=False
        while fast and fast.next :
            if not met:
                fast=fast.next.next
                slow=slow.next
                if slow==fast:
                    met=True
                    slow=head
            else:
                if slow==fast:
                    return fast
                fast=fast.next
                slow=slow.next
        return None