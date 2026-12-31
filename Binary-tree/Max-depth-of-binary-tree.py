class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        if root is None:
            return 0

        l_d = self.maxDepth(root.left)
        r_d = self.maxDepth(root.right)

        return 1 + max(l_d, r_d)
