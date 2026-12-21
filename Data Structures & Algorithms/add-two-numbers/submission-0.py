# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        n1, n2 = "", ""
        cur = l1
        while cur is not None:
            n1 += str(cur.val)
            cur = cur.next
        cur = l2
        while cur is not None:
            n2 += str(cur.val)
            cur = cur.next
        n1 = int(n1[::-1])
        n2 = int(n2[::-1])
        n3 = str(n1 + n2)
        n3 = n3[::-1]
        dummy = ListNode()
        cur = dummy
        for char in n3:
            cur.next = ListNode(int(char))
            cur = cur.next
        return dummy.next
            



        