class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> int:

        def path_from(node, current_sum):
            if node is None:
                return 0

            current_sum += node.val
            count = 0

            if current_sum == targetSum:
                count += 1

            count += path_from(node.left, current_sum)
            count += path_from(node.right, current_sum)

            return count

        def count_paths(node):
            if node is None:
                return 0

            return (
                path_from(node, 0)
                + count_paths(node.left)
                + count_paths(node.right)
            )

        return count_paths(root)
