"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        def bfs(node):
            oldToNew = {}
            q = deque([node])
            while q:
                old = q.popleft()
                if old not in oldToNew:
                    new = Node(old.val)
                    oldToNew[old] = new
                for n in old.neighbors:
                    if n not in oldToNew:
                        oldToNew[n] = Node(n.val)
                        q.append(n)
                    new.neighbors.append(oldToNew[n])
            return oldToNew[node]
        bfs(node)