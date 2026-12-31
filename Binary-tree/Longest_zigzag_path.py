class Solution:
    def longestZigZag(self, root: TreeNode | None) -> int:
        longest = 0

        def get_length(node, direction, length):
            nonlocal longest

            if node is None:
                return

            longest = max(longest, length)

            if direction == "left":
                get_length(node.right, "right", length + 1)
                get_length(node.left, "left", 1)
            else:
                get_length(node.right, "right", 1)
                get_length(node.left, "left", length + 1)

        if root is None:
            return 0

        get_length(root, "left", 0)
        get_length(root, "right", 0)

        return longest
