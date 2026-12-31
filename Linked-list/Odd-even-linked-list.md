## 30.3.1 Problem in My Own Words

I am given the head of a singly linked list. I need to rearrange its nodes so that all nodes at odd positions come first, followed by all nodes at even positions. The original order within each group must remain unchanged. The positions are based on their locations in the list, not their values.

## 30.3.2 Key Idea / Pattern

Use three pointers: `odd`, `even`, and `even_head`.

- `odd` tracks the current odd-positioned node.
- `even` tracks the current even-positioned node.
- `even_head` saves the beginning of the even chain so we can attach it after the odd chain.

Instead of changing node values or creating another list, I rearrange the existing nodes by updating their `.next` references.

## 30.3.3 Step-by-Step Approach

1. **Handle edge cases:** If the list is empty or contains only one node, return `head` because no rearrangement is needed.
2. **Initialize pointers:** Set `odd = head`, `even = head.next`, and save `even_head = head.next`.
3. **Process the nodes:** Use `while even and even.next` to ensure the even node and the next node exist.
4. **Connect odd nodes:** Set `odd.next = even.next` to connect the current odd node to the next odd node, then move `odd` forward.
5. **Connect even nodes:** Set `even.next = odd.next` to connect the current even node to the next even node, then move `even` forward.
6. **Join both chains:** After the loop, connect the end of the odd chain to the beginning of the even chain using `odd.next = even_head`.
7. **Return the result:** Return `head`, which still points to the beginning of the rearranged list.

## 30.3.4 Walkthrough on an Example

**Input:**

```python
head = [1, 2, 3, 4, 5]
```

**Step 1: Initialize pointers.**

```python
odd = 1
even = 2
even_head = 2
```

**Step 2: First iteration**

Connect node `1` to node `3`:

```python
odd.next = even.next
odd = odd.next
```

Then connect node `2` to node `4`:

```python
even.next = odd.next
even = even.next
```

The chains are now:

```text
Odd:  1 → 3 → 4 → 5
Even: 2 → 4 → 5
```

**Step 3: Second iteration**

Connect node `3` to node `5`, then move `odd` to node `5`. There is no next node after `5`, so the loop stops.

**Step 4: Join both chains.**

```python
odd.next = even_head
```

This connects node `5` to node `2`.

The final linked list is:

```text
1 → 3 → 5 → 2 → 4 → None
```

**Output:**

```python
[1, 3, 5, 2, 4]
```

## 30.3.5 Complexity

**Time Complexity: O(n)**

We traverse the linked list using the odd and even pointers. Each iteration processes up to two nodes using constant-time pointer operations. Since every node is visited at most once, the total time grows linearly with the number of nodes, giving O(n).

**Space Complexity: O(1)**

We only use three pointers: `odd`, `even`, and `even_head`. We rearrange the existing nodes without creating additional nodes or lists, so the extra space remains constant.

## 30.3.6 Edge Cases

- **Empty list:** `[]` → `[]`
- **One node:** `[1]` → `[1]`
- **Two nodes:** `[1, 2]` → `[1, 2]`
- **Odd number of nodes:** `[1, 2, 3, 4, 5]` → `[1, 3, 5, 2, 4]`
- **Even number of nodes:** `[1, 2, 3, 4, 5, 6]` → `[1, 3, 5, 2, 4, 6]`

## 30.3.7 Attempts and Mistakes

Initially, I thought about traversing the entire linked list and storing odd-positioned and even-positioned values in separate lists. However, that approach would collect values rather than rearrange the original nodes.

I learned to use pointers to separate the existing nodes into two chains. I also understood why `even_head` is necessary: since the `even` pointer moves forward, we need to save the beginning of the even chain so we can connect it to the odd chain at the end.

This helped me understand how to rearrange linked lists by changing node references instead of moving their values.
