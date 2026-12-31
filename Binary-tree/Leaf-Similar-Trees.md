## 34.3.1 Problem in My Own Words

Given two binary trees, I need to determine whether their leaf nodes produce the same sequence of values when visited from left to right. A leaf is a node that has no left or right child. If both trees have the same leaf sequence in the same order, I return `True`; otherwise, I return `False`.

## 34.3.2 Key Idea / Pattern

The main idea is to use **Depth-First Search (DFS)** with recursion to visit every node and collect the leaf values in a list. I use a helper function called `get_leaves()` to traverse each tree. After collecting the leaf values from both trees, I compare the two lists.

## 34.3.3 Step-by-Step Approach

1. Create two empty lists, `root1_leaf` and `root2_leaf`, to store the leaf values of each tree.
2. Define a recursive helper function `get_leaves(root, leaves)`:
   - If the current node is `None`, return.
   - If the node has no left or right child, append its value to the list and return.
   - Otherwise, recursively visit the left child first, then the right child.
3. Call the helper function for both trees to collect their leaf values.
4. Compare the two lists and return the result.

## 34.3.4 Walkthrough on an Example

Suppose the two trees produce these leaf sequences:

- Tree 1: `[6, 7, 4, 2, 9]`
- Tree 2: `[6, 7, 4, 2, 9]`

The helper function visits each tree from left to right and adds only the leaf values to its respective list. After traversal, both lists contain the same values in the same order.

Therefore, `root1_leaf == root2_leaf` evaluates to `True`, so the function returns `True`.

## 34.3.5 Complexity

**Time Complexity: O(n + m)**

The algorithm visits every node in both trees once. If the first tree has `n` nodes and the second tree has `m` nodes, the total traversal time is O(n + m). Comparing the two leaf lists also takes at most O(n + m) time.

**Space Complexity: O(n + m)**

The two lists store the leaf values from both trees. Additionally, recursion uses stack space depending on the height of each tree. Therefore, the overall space complexity is O(n + m).

## 34.3.6 Edge Cases

- Both trees are empty: Both leaf lists are empty, so the result is `True`.
- One tree is empty: The result is `False` if the other tree contains a leaf.
- A tree contains only one node: Its root is also its only leaf.
- Different leaf values: The result is `False`.
- Same leaf values in a different order: The result is `False`.

## 34.3.7 Attempts and Mistakes

My first attempt had several issues. I checked whether the root was `None` and then tried to access `root.val`, even though a `None` value does not have a node value. I also used `root` instead of the correct tree variables and called `leafSimilar()` recursively even though that function was designed to compare two trees rather than collect leaf values.

After correcting my approach, I used a separate recursive helper function to collect the leaf values from each tree. The final solution was accepted by LeetCode.
