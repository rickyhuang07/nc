"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None
        oldToNew = {}
        cur = head
        while cur is not None:
            newNode = Node(cur.val)
            oldToNew[cur] = newNode
            cur = cur.next
        cur = head
        while cur is not None:
            if cur.next is not None:
                oldToNew[cur].next = oldToNew[cur.next]
            else:
                cur.next = None
            if cur.random is not None:
                oldToNew[cur].random = oldToNew[cur.random]
            else:
                oldToNew[cur].random = None
            cur = cur.next
        return oldToNew[head]


        
        
        