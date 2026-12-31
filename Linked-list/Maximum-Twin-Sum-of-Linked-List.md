## 32.3.1 Problem in My Own Words

Given an even-length linked list, I need to find the maximum sum of its twin nodes. The first node is paired with the last node, the second with the second-last, and so on. I must calculate each pair's sum and return the largest one.

## 32.3.2 Key Idea / Pattern

I use a **stack (Python list)** to store all node values. Since a stack follows LIFO (Last In, First Out), popping values gives me the nodes in reverse order. I then traverse the linked list again and add each current node's value to the corresponding popped value.

## 32.3.3 Step-by-Step Approach

1. Initialize `max_sum = 0` to store the largest twin sum.
2. Create an empty list called `reverse` to store node values.
3. Traverse the linked list and append every node's value to `reverse`.
4. Reset `curr = head` to start traversing from the beginning again.
5. Use `range(len(reverse) // 2)` to process only half of the nodes because each twin pair only needs to be calculated once.
6. In each iteration:
   - Add `curr.val` to the value returned by `reverse.pop()`.
   - Update `max_sum` using `max()`.
   - Move to the next node using `curr = curr.next`.
7. Return `max_sum`.

## 32.3.4 Walkthrough on an Example

Given:

`head = [5, 4, 2, 1]`

After the first traversal:

`reverse = [5, 4, 2, 1]`

The second traversal processes half of the nodes:

- First iteration: `5 + 1 = 6`, so `max_sum = 6`.
- Second iteration: `4 + 2 = 6`, so `max_sum = 6`.

The maximum twin sum is `6`.

## 32.3.5 Complexity

**Time Complexity: O(n)**

The first traversal visits all n nodes to store their values. The second traversal processes half of the nodes. Therefore, the total time complexity is O(n).

**Space Complexity: O(n)**

The `reverse` list stores all n node values, requiring O(n) additional space.

## 32.3.6 Edge Cases

- **Minimum even-length list:** `[1, 2]` returns `3`.
- **All equal values:** `[4, 4, 4, 4]` returns `8`.
- **Different twin sums:** `[4, 2, 2, 3]` returns `7`.

## 32.3.7 Attempts and Mistakes

My first attempt successfully traversed the linked list and stored all node values in the `reverse` list. However, I got stuck when trying to calculate the twin sums.

In my next attempt, I added the current node's value to the value returned by `reverse.pop()`, but forgot to move `curr` to the next node inside the second loop. This caused the loop to keep processing the same node. I corrected it by adding `curr = curr.next` and processing only half of the nodes. The final solution was accepted.
