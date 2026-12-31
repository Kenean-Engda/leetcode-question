class Solution:
    def goodNodes(self, root: TreeNode | None) -> int:

        def count_good(node, max_value):
            if node is None:
                return 0

            goods = 0

            if node.val >= max_value:
                goods += 1

            new_max = max(max_value, node.val)

            L_d = count_good(node.left, new_max)
            R_d = count_good(node.right, new_max)

            return goods + L_d + R_d

        if root is None:
            return 0

        return count_good(root, root.val)
