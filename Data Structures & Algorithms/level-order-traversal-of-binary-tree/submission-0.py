# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        q = deque()
        q.append(root)
        res = []

        
        while q:
            l = len(q)
            level = []
            for n in range(l):
                c = q.popleft()
                if c:
                    level.append(c.val)
                    q.append(c.left)
                    q.append(c.right)
            if level:
                res.append(level)
        return res
