### 37.3.1 Problem in My Own Words

I am given the root of a binary tree, and I need to find the longest ZigZag path in the tree. A ZigZag path is a path where I move from a node to its left child, then its right child, or from its right child to its left child, continuously alternating directions. The path can start at any node, and its length is measured by the number of edges, not the number of nodes.

### 37.3.2 Key Idea / Pattern

The main idea is to use DFS with recursion to explore both directions of the tree. I need to track three things: the current node, the direction of the previous move, and the current ZigZag length.

If the previous move was left, the next move must be right to continue the ZigZag. If I move left again, the ZigZag breaks, and a new path starts with length 1. The same rule applies in the opposite direction.

I also use `longest` to keep track of the maximum ZigZag length found during traversal.

### 37.3.3 Step-by-Step Approach

1. Initialize `longest = 0` to store the longest ZigZag path found.

2. Create a recursive helper function `get_length(node, direction, length)` to explore the tree while tracking the current direction and path length.

3. Use `nonlocal longest` so the helper function can update the variable defined in the main function.

4. If `node` is `None`, stop that recursive call because there is no node to explore.

5. Update the maximum using `longest = max(longest, length)`.

6. If the previous direction was `"left"`:
   - Move to the right child and increase the length by 1 because the direction alternates.
   - Move to the left child and reset the length to 1 because the direction repeats.

7. Otherwise, if the previous direction was `"right"`:
   - Move to the left child and increase the length by 1.
   - Move to the right child and reset the length to 1.

8. If the root is `None`, return 0.

9. Start the recursive exploration from the root in both directions with an initial length of 0.

10. Return `longest` after exploring the tree.

### 37.3.4 Walkthrough on an Example

Consider the following tree:

```text
       1
      / \
     2   3
      \   \
       4   5
      /
     6
      \
       7
```

One possible ZigZag path is:

`1 → 2 → 4 → 6 → 7`

The directions are:

- 1 → 2: Left
- 2 → 4: Right
- 4 → 6: Left
- 6 → 7: Right

The directions alternate continuously, giving a path length of 4 edges.

The algorithm explores both children at every node, tracks the current length, and updates `longest` whenever it finds a longer path.

**Output:** `4`

### 37.3.5 Complexity Analysis

**Time Complexity: O(n)**

The algorithm visits every node twice at most, once for each possible starting direction. Since each visit performs constant-time operations, the total time complexity is O(n), where n is the number of nodes in the tree.

**Space Complexity: O(h)**

The recursive calls use memory through the call stack. The maximum recursion depth depends on the height of the tree, represented by h. In the worst case, when the tree is completely unbalanced, the space complexity becomes O(n).

### 37.3.6 Edge Cases

- **Empty tree:** If the root is `None`, return 0.
- **Single node:** There are no edges, so the longest ZigZag length is 0.
- **Only left or right children:** The algorithm handles these trees and resets the path whenever the direction repeats.
- **Alternating directions:** The algorithm correctly counts consecutive alternating edges.
- **ZigZag starting from a lower node:** Since every node is explored, the algorithm can find a path that does not start at the root.

### 37.3.7 Attempts and Mistakes

My first attempt used `direction == node.right` and `direction == node.left`, but I was comparing a direction with a tree node instead of representing the direction using strings.

In my next attempt, I changed the direction into `node.left` or `node.right` instead of keeping it as `"left"` or `"right"`. I also struggled with passing the correct arguments into recursive calls and determining when to increase or reset the path length.

After breaking the problem into smaller parts, I used two recursive calls at each node to explore both children and correctly handled continuing or restarting the ZigZag path. My final solution was **Accepted** on LeetCode.
