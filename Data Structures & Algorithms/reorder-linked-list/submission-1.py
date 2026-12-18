# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        dq = deque()
        curr = head
        while curr:
            deque.append(curr)
            curr = curr.next
        curr = ListNode()
        while len(dq) > 1:
            curr.next = dq.leftpop()
            curr = curr.next
            curr = dq.pop()
            curr = curr.next
        if dq:
            curr.next = dq.pop()
            curr = curr.next
            curr.next = None

        return head
        