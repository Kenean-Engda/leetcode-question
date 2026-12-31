## 31.3.1 Problem in My Own Words

I am given the head of a singly linked list, and I need to reverse the order of its nodes. Each node should point to the previous node instead of the next one, and I must return the new head of the reversed list.

## 31.3.2 Key Idea / Pattern

Use three pointers: `prev`, `curr`, and `next_node`.

The main idea is to reverse each node's `.next` reference while traversing the list. Since changing a node's connection would lose access to the remaining nodes, I first save the next node using `next_node`. Then I reverse the connection and move the pointers forward.

## 31.3.3 Step-by-Step Approach

1. **Initialize pointers:** Set `prev = None` and `curr = head`. The previous node is initially `None` because the original first node will become the last node.
2. **Traverse the list:** Continue while `curr` is not `None`.
3. **Save the next node:** Set `next_node = curr.next` so the remaining list is not lost.
4. **Reverse the connection:** Set `curr.next = prev` to make the current node point backward.
5. **Move pointers forward:** Set `prev = curr` and `curr = next_node` to process the next node.
6. **Return the new head:** When traversal finishes, `prev` points to the last original node, which is now the first node of the reversed list.

## 31.3.4 Walkthrough on an Example

**Input:**

```python id="h1h3ks"
head = [1, 2, 3]
```

Initially:

```python id="b3b2j9"
prev = None
curr = 1
```

**Step 1:** Save node `2` and reverse node `1`'s connection.

```python id="4dzn4p"
next_node = curr.next
curr.next = prev
```

Now node `1` points to `None`.

**Step 2:** Move the pointers.

```python id="ap4p7k"
prev = curr
curr = next_node
```

Now `prev` points to node `1`, and `curr` points to node `2`.

**Step 3:** Repeat the same process for nodes `2` and `3`, reversing their connections.

At the end:

```text id="c38snm"
3 → 2 → 1 → None
```

Now `curr` is `None`, and `prev` points to node `3`, the new head.

**Output:**

```python id="k3rj4s"
[3, 2, 1]
```

## 31.3.5 Complexity

**Time Complexity: O(n)**

We traverse the linked list once, processing each node with a constant number of pointer operations. Since the number of operations grows proportionally to the number of nodes, the total time complexity is O(n).

**Space Complexity: O(1)**

We only use three pointers: `prev`, `curr`, and `next_node`. We reverse the existing node connections without creating another list or additional nodes, so the extra space remains constant.

## 31.3.6 Edge Cases

- **Empty list:** `[]` → `[]`
- **One node:** `[1]` → `[1]`
- **Two nodes:** `[1, 2]` → `[2, 1]`
- **Multiple nodes:** `[1, 2, 3, 4, 5]` → `[5, 4, 3, 2, 1]`

## 31.3.7 Attempts and Mistakes

I used the iterative pointer reversal approach with three pointers: `prev`, `curr`, and `next_node`.

The important thing I learned was that I must save the next node before changing the current node's `.next` reference. Otherwise, I would lose access to the remaining linked list.

I also learned why `prev` starts at `None` and why it becomes the new head after the traversal finishes.
