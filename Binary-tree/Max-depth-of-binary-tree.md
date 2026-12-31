## 33.3.1 Problem in My Own Words

Given the root of a binary tree, I need to find its maximum depth. The maximum depth is the number of nodes along the longest path from the root node to the farthest leaf node.

## 33.3.2 Key Idea / Pattern

I use **Depth-First Search (DFS) with recursion** to explore the binary tree. The function calculates the maximum depth of the left and right subtrees separately. It then chooses the larger depth and adds `1` to count the current node.

The main formula is:

`1 + max(left_depth, right_depth)`

If the current node is `None`, I return `0` because an empty tree has no depth.

## 33.3.3 Step-by-Step Approach

1. Check whether the current node is `None`. If it is, return `0` as the base case.
2. Calculate the maximum depth of the left subtree using `self.maxDepth(root.left)`.
3. Calculate the maximum depth of the right subtree using `self.maxDepth(root.right)`.
4. Use `max(l_d, r_d)` to choose the deeper subtree.
5. Add `1` to count the current node and return the result.

The recursive calls continue exploring the tree until they reach nodes without children. They then return their calculated depths back to their parent nodes.

## 33.3.4 Walkthrough on an Example

Given:

`root = [3, 9, 20, None, None, 15, 7]`

The recursive function explores the left and right subtrees.

- Node `9` has no children, so its depth is `1 + max(0, 0) = 1`.
- Node `15` has no children, so its depth is `1`.
- Node `7` has no children, so its depth is `1`.
- Node `20` receives left depth `1` and right depth `1`, so its depth is `1 + max(1, 1) = 2`.
- Finally, node `3` receives left depth `1` and right depth `2`, so its depth is `1 + max(1, 2) = 3`.

Therefore, the maximum depth is `3`.

## 33.3.5 Complexity

**Time Complexity: O(n)**

The function visits every node in the binary tree exactly once to calculate its depth. Therefore, the time complexity is O(n), where n is the number of nodes.

**Space Complexity: O(h)**

The recursive calls use the call stack to remember unfinished function calls. The maximum number of calls stored at once depends on the height of the tree, so the auxiliary space complexity is O(h). In the worst case of a completely unbalanced tree, this becomes O(n).

## 33.3.6 Edge Cases

- **Empty tree:** `root = None` returns `0`.
- **Single node:** A tree containing only the root returns `1`.
- **One-sided tree:** A tree where nodes only have left or right children returns the number of nodes along that path.

## 33.3.7 Attempts and Mistakes

My first implementation had two naming mistakes. I called `maxDepth()` directly instead of using `self.maxDepth()` to call the method recursively inside the class. I also defined the variables as `l_d` and `r_d` but used `left_depth` and `right_depth` in the return statement. I corrected both issues, and the final solution was accepted.
