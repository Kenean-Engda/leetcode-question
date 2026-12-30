## 29.3.1 Problem in My Own Words

I am given the head of a singly linked list, and I need to delete its middle node and return the modified linked list. If the list has an even number of nodes, I delete the second middle node. If there is only one node, I return an empty list.

## 29.3.2 Key Idea / Pattern

First, count the total number of nodes to find the middle index using `length // 2`. Then traverse the list again to reach the node immediately before the middle node. By changing its `next` reference, I can skip the middle node and effectively delete it.

## 29.3.3 Step-by-Step Approach

1. **Handle edge cases:** If `head` is `None` or there is only one node, return `None`.
2. **Count the nodes:** Traverse the linked list using `curr` and increase `length` for every node.
3. **Find the middle:** Calculate `middle = length // 2`. This gives the correct middle index, including the second middle node for even-length lists.
4. **Reset the pointer:** Set `curr = head` to start traversing again.
5. **Reach the previous node:** Use a loop to move `curr` to the node immediately before the middle.
6. **Delete the middle:** Set `curr.next = curr.next.next` to skip the middle node.
7. **Return the list:** Return `head` because the first node remains unchanged.

## 29.3.4 Walkthrough on an Example

**Input:**

```python
head = [1, 2, 3, 4, 5]
```

**Step 1: Count the nodes.**

After traversing the list:

```python
length = 5
```

**Step 2: Find the middle index.**

```python
middle = length // 2
middle = 5 // 2 = 2
```

The middle node is at index `2`, containing `3`.

**Step 3: Reach the previous node.**

We move `curr` to index `middle - 1`, which is index `1`, containing `2`.

**Step 4: Delete the middle node.**

```python
curr.next = curr.next.next
```

This makes node `2` point directly to node `4`, skipping node `3`.

**Before:**

```text
1 → 2 → 3 → 4 → 5
```

**After:**

```text
1 → 2 → 4 → 5
```

**Output:**

```python
[1, 2, 4, 5]
```

## 29.3.5 Complexity

**Time Complexity: O(n)**

We traverse the linked list once to count the total number of nodes and then traverse it again to reach the node before the middle. Since both traversals take time proportional to the number of nodes, the overall time complexity is O(n).

**Space Complexity: O(1)**

We only use a few variables, such as `length`, `middle`, and `curr`. We do not create another linked list or use extra data structures, so the space required remains constant regardless of the input size.

## 29.3.6 Edge Cases

- **Empty list:** `[]` → `[]`
- **One node:** `[1]` → `[]`
- **Two nodes:** `[1, 2]` → `[1]`
- **Odd number of nodes:** `[1, 2, 3, 4, 5]` → `[1, 2, 4, 5]`
- **Even number of nodes:** `[1, 2, 3, 4, 5, 6]` → `[1, 2, 3, 5, 6]`

## 29.3.7 Attempts and Mistakes

In my first attempt, I successfully counted the total number of nodes and tried to calculate the middle position. However, I was unsure how to continue with the deletion.

I initially used separate conditions for odd and even lengths, but realized that `length // 2` works for both cases because linked-list traversal uses zero-based indexing.

I also learned that I must stop at the node before the middle, not the middle itself, because I need to change the previous node's `next` reference to skip the node I want to delete.

This helped me understand how linked-list traversal and node references work.
