# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        h = []
        def dfs(root):
            if root is None:
                return
            else:
                h.append(root.val)
                dfs(root.left)
                dfs(root.right)
        dfs(root)
        heapq.heapify(h)
        count = 0
        res = 0
        print(h)
        while count != k:
            res = heapq.heappop(h)
            count+=1
        return res