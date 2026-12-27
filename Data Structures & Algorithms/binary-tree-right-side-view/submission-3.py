# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
        res = [root.val]
        q = deque([root])
        count = 1
        while count:
            temp = 0
            for i in range (count):
                node = q.popleft()
                if node.left:
                    temp += 1
                    q.append(node.left)
                if node.right:
                    temp += 1
                    q.append(node.right)
            print(res)
            if q:
                res.append(q[-1].val)
            count = temp
        return res
            

            

        