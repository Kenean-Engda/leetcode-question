### 38.3.1 Problem in My Own Words

I am given the root of a binary tree and two nodes, `p` and `q`. My task is to find their Lowest Common Ancestor (LCA). The Lowest Common Ancestor is the deepest node in the tree that has both `p` and `q` as descendants. A node can also be an ancestor of itself, which means one of the given nodes can be the Lowest Common Ancestor.

### 38.3.2 Key Idea / Pattern

The main idea is to use DFS with recursion to search both the left and right subtrees. Instead of searching from the root downward while trying to determine the answer, I allow each recursive call to return whether it found one of the target nodes.

If the left and right subtrees both return a node, it means `p` and `q` were found on different sides, so the current node is their Lowest Common Ancestor. If only one side returns a node, I pass that result upward.

### 38.3.3 Step-by-Step Approach

1. Check whether the current `root` is `None`. If it is, return `None` because there is no node to search.

2. Check whether the current node is equal to `p` or `q`. If it is, return the current node because we have found one of the target nodes.

3. Recursively search the left subtree using `self.lowestCommonAncestor(root.left, p, q)` and store the result in `left`.

4. Recursively search the right subtree using `self.lowestCommonAncestor(root.right, p, q)` and store the result in `right`.

5. Check whether both `left` and `right` contain a node. If they do, return the current `root` because the two target nodes were found in different subtrees.

6. If only `left` contains a node, return `left`. Otherwise, return `right`. This allows the found node to be passed back to the parent recursive call.

7. Eventually, the recursion returns the Lowest Common Ancestor.

### 38.3.4 Walkthrough on an Example

Consider the following tree:

```text id="38tree"
        3
       / \
      5   1
     / \ / \
    6  2 0  8
      / \
     7   4
```

Let `p = 5` and `q = 1`.

- Starting at node `3`, the algorithm searches both subtrees.
- The left subtree finds node `5`, so it returns node `5`.
- The right subtree finds node `1`, so it returns node `1`.
- Back at node `3`, both `left` and `right` contain nodes.
- Therefore, the algorithm returns node `3`.

**Output:** Node with value `3`.

### 38.3.5 Complexity Analysis

**Time Complexity: O(n)**

The algorithm visits each node at most once while searching the tree. Each visit performs a constant number of operations, so the total time complexity is O(n), where n is the number of nodes in the tree.

**Space Complexity: O(h)**

The recursive calls use memory through the call stack. The maximum number of active recursive calls depends on the height of the tree, represented by h. In the worst case, when the tree is completely unbalanced, the space complexity becomes O(n).

### 38.3.6 Edge Cases

- **Empty tree:** If the root is `None`, return `None`.
- **One target is the root:** The root is returned if it matches either `p` or `q`.
- **One target is an ancestor of the other:** The ancestor is returned as the Lowest Common Ancestor.
- **Targets in different subtrees:** Their first common ancestor is returned.
- **Targets in the same subtree:** The result from that subtree is passed upward until their common ancestor is found.

### 38.3.7 Attempts and Mistakes

I did not make a separate coding attempt before receiving the solution. I first requested the complete solution and explanation, then submitted the provided recursive DFS implementation to LeetCode, where it was **Accepted**.
