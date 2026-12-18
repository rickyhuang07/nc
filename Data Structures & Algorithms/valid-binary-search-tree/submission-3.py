# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True
        if (not root.left or not root.right) or (root.left.val < root.val and root.right.val > root.val):
            return self.isValidBST(root.left) and self.isValidBST(root.right)
        else:
            return False