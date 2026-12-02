# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        res = [True]
        def isBalanced(root):
            if root is None:
                return 0
            else:
                l = isBalanced(root.left) + 1
                r = isBalanced(root.right) + 1
                if l-r > 1 or r-l > 1:
                    res[0] = False
                return max(l, r)
        isBalanced(root)
        return res[0]