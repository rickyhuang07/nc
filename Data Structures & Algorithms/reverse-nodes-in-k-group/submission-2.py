# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode()
        dummy.next = head
        tail = dummy
        while True:
            cur = tail.next
            kthNode = self.getKthNode(tail, k)
            if not kthNode:
                break
            newHead = kthNode.next
            temp = cur
            newtail = cur
            cur = cur.next
            for i in range (k - 1):
                nextNode = cur.next
                cur.next = temp
                temp = cur
                cur = nextNode
            tail.next = kthNode
            newtail.next = newHead
            tail = newtail
        return dummy.next



    def getKthNode(self, cur, k):
        while cur and k > 0:
            cur = cur.next
            k -= 1
        return cur

        