## 36.3.1 Problem in My Own Words

Given the root of a binary tree and a target sum, I need to count the number of downward paths whose node values add up to the target. A path must move from parent to child, but it does not have to start at the root or end at a leaf. The function should return the total number of valid paths.

## 36.3.2 Key Idea / Pattern

The main idea is to use two recursive helper functions with different responsibilities. The `path_from()` function explores downward from a chosen starting node and counts paths that reach the target sum. The `count_paths()` function visits every node in the tree and treats each node as a possible starting point. By adding the results from the current node and its left and right subtrees, we count all valid paths.

## 36.3.3 Step-by-Step Approach

1. Define `path_from(node, current_sum)` to explore paths starting at a particular node.
2. If the current node is `None`, return `0`.
3. Add the current node's value to `current_sum`.
4. Initialize `count = 0`.
5. If `current_sum == targetSum`, increase `count` by `1`.
6. Recursively explore the left and right children while carrying the current sum.
7. Return the total number of valid paths found from that starting node.
8. Define `count_paths(node)` to visit every node in the tree.
9. If the node is `None`, return `0`.
10. Count paths starting from the current node using `path_from(node, 0)`.
11. Add the results from recursively checking the left and right subtrees.
12. Return `count_paths(root)` to get the total number of valid paths in the tree.

## 36.3.4 Walkthrough on an Example

Consider this tree with `targetSum = 8`:

```text id="5tpt1p"
       10
      /  \
     5   -3
    / \    \
   3   2    11
  / \   \
  3 -2   1
```

The algorithm starts by checking paths beginning at the root. It then explores paths starting at every other node.

Some valid paths are:

- `5 → 3`, because `5 + 3 = 8`.
- `5 → 2 → 1`, because `5 + 2 + 1 = 8`.
- `-3 → 11`, because `-3 + 11 = 8`.

The `path_from()` helper finds valid paths starting from a selected node, while `count_paths()` makes sure every node is considered as a possible starting point. The total number of valid paths is `3`.

## 36.3.5 Complexity

**Time Complexity: O(n²)**

The `count_paths()` function visits every node and uses `path_from()` to explore downward paths from each starting node. In the worst case, such as a skewed tree, each starting node may require exploring many remaining nodes. Therefore, the worst-case time complexity is O(n²).

**Space Complexity: O(h)**

The recursive calls use stack space depending on the height of the tree. The two helper functions do not store additional lists or collections. Therefore, the auxiliary space complexity is O(h), where `h` is the tree height, and the worst case is O(n).

## 36.3.6 Edge Cases

- Empty tree: Return `0` because no paths exist.
- Single-node tree equal to the target: Return `1`.
- Single-node tree not equal to the target: Return `0`.
- Negative node values: They must be included because they can contribute to a valid sum.
- Multiple paths with the same sum: Count every valid path separately.
- Path starting below the root: It must still be considered because paths can begin at any node.

## 36.3.7 Attempts and Mistakes

My initial attempt was to create a helper function called `count()` and another helper called `get_sum()`, but I got stuck while trying to build the recursive logic for accumulating the path sum and counting valid paths.

I then used two separate recursive helpers with different responsibilities. `path_from()` explores paths starting from one node, while `count_paths()` visits every node and considers it as a possible starting point. This approach was accepted by LeetCode.
