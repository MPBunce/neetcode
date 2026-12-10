# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if root is None:
            return []
        else:
            q = deque([root])
            res = []
            while q:
                qc = q.copy()
                for i in range(len(qc)):
                    q.popleft()

                res.append(qc[-1].val)
                for n in qc:
                    if n.left:
                        q.append(n.left)
                    if n.right:
                        q.append(n.right)
            return res