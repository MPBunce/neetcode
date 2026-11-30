
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        res=[0]
        def dfs(root):
            if root is None:
                return 0
            else:
                l= dfs(root.left)
                r = dfs(root.right)
                res[0] = max(res[0], l +r)
                return 1 + max(l, r)
        dfs(root)
        return res[0]