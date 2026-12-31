## 35.3.1 Problem in My Own Words

Given the root of a binary tree, I need to count how many nodes are considered good. A node is good if its value is greater than or equal to every value encountered on the path from the root to that node. I must traverse the entire tree and return the total number of good nodes.

## 35.3.2 Key Idea / Pattern

The main idea is to use Depth-First Search (DFS) with recursion while keeping track of the maximum value encountered along the current path. For every node, I compare its value with the maximum value passed from its ancestors. If its value is greater than or equal to that maximum, it is a good node. I then explore its left and right subtrees and add their results.

## 35.3.3 Step-by-Step Approach

1. Check whether the root is `None`. If it is, return `0`.
2. Define a recursive helper function `count_good(node, max_value)` that receives the current node and the largest value encountered on its path.
3. If the current node is `None`, return `0`.
4. Initialize `goods = 0` for the current node.
5. Check whether `node.val >= max_value`. If true, increase `goods` by `1`.
6. Update the maximum value using `new_max = max(max_value, node.val)`.
7. Recursively count good nodes in the left and right children, passing `new_max` to both calls.
8. Return `goods + L_d + R_d` to combine the count from the current node and both subtrees.
9. Start the recursion with `count_good(root, root.val)`.

## 35.3.4 Walkthrough on an Example

Consider this tree:

```text
          3
         / \
        1   4
       /   / \
      3   1   5
```

The traversal works as follows:

- Root `3`: Good because `3 >= 3`.
- Left child `1`: Not good because `1 < 3`.
- Its left child `3`: Good because `3 >= 3`.
- Right child `4`: Good because `4 >= 3`.
- Left child of `4`, which is `1`: Not good because `1 < 4`.
- Right child of `4`, which is `5`: Good because `5 >= 4`.

The recursive calls return the counts from their subtrees. The root combines them as `1 + 1 + 2 = 4`. Therefore, the total number of good nodes is `4`.

## 35.3.5 Complexity

**Time Complexity: O(n)**

The algorithm visits every node in the binary tree exactly once. At each node, it performs constant-time comparisons and maximum-value calculations. Therefore, the total time complexity is O(n), where `n` is the number of nodes.

**Space Complexity: O(h)**

The recursive calls use stack space depending on the height of the tree. In a balanced tree, the height is approximately O(log n), while in a completely unbalanced tree, it can reach O(n). Therefore, the worst-case auxiliary space complexity is O(n).

## 35.3.6 Edge Cases

- Empty tree: Return `0` because there are no nodes.
- Single-node tree: Return `1` because the root is always good.
- All nodes have the same value: Every node is good because its value is equal to the maximum.
- Increasing values along a path: Every node on that path is good.
- Decreasing values along a path: Only the root may be good.

## 35.3.7 Attempts and Mistakes

In my first attempt, I initialized `goods = 1` and compared only the immediate left and right children with the root. This did not correctly check deeper nodes against the maximum value along the entire path. I also used `root.left.val` and `root.right.val` without properly handling the possibility that a child could be `None`.

In my second attempt, I introduced `L_max` and `R_max`, but I was not carrying the maximum value from the ancestors into the recursive calls. I also called `goodNodes()` without using `self` and did not add the recursive results to the total count.

I corrected the approach by creating a recursive helper function that passes the maximum value down the tree and returns the total number of good nodes from each subtree.
