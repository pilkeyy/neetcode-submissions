# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        d = 0
        def aux(root):
            nonlocal d
            if not root:
                return 0
            left = aux(root.left)
            right = aux(root.right)
            d = max(d, left + right)
            return 1 + max(left,right)

        aux(root)
        return d