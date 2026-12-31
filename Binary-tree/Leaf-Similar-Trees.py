class Solution:
    def leafSimilar(self, root1: TreeNode | None, root2: TreeNode | None) -> bool:
        root1_leaf = []
        root2_leaf = []

        def get_leaves(root, leaves):
            if root is None:
                return

            if root.left is None and root.right is None:
                leaves.append(root.val)
                return

            get_leaves(root.left, leaves)
            get_leaves(root.right, leaves)

        get_leaves(root1, root1_leaf)
        get_leaves(root2, root2_leaf)

        return root1_leaf == root2_leaf
