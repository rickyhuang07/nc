# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        res = []
        return self.inorder(root, res)
    def inorder(self, node, sortedlist):
        while node:
            if node.left:
                sortedlist.append(self.inorder(node.left), sortedlist)
            sortedlist.append(node)
            if node.right:
                sortedlist.append(self.inorder(node.right), sortedlist)
        return sortedlist
            


