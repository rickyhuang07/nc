# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        dq1 = deque()
        dq2 = deque()
        if p:
            dq1.append(p)
        if q:
            dq2.append(q)
        while dq1 and dq2:
            n1 = dq1.popleft()
            n2 = dq2.popleft()
            if n1.left.val != n2.left.val or n1.right.val != n2.right.val:
                return False
            else:
                if n1.left and n1.right and n2.left and n2.right:
                    dq1.append(n1.left)
                    dq1.append(n1.right)
                    dq2.append(n2.left)
                    dq2.append(n2.right)
        return True
         
