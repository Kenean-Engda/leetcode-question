## 1. Problem in My Own Words

Given a binary array containing only `0`s and `1`s, I need to find the longest contiguous subarray containing only `1`s after deleting exactly one element from the original array.

I can delete either a `0` or a `1`, but I must delete exactly one element. This means even if the entire array contains only `1`s, I still need to remove one of them.

For example, if I have:

`nums = [1, 1, 0, 1, 1, 1]`

I can delete the `0` and get:

`[1, 1, 1, 1, 1]`

The longest subarray of `1`s after the deletion has length `5`.

## 2. Key Idea / Pattern

I can solve this using a variable-size sliding window, similar to LeetCode 1004 – Max Consecutive Ones III.

Instead of allowing up to `k` zeros, I allow **at most one zero** inside my current window.

I use two pointers:

- `left` marks the beginning of my window.
- `right` marks the end of my window.

I also use `zeros` to count how many zeros are inside the window.

Whenever I encounter a zero, I increase `zeros`. If the window contains more than one zero, I move `left` forward until the window contains at most one zero again.

The important difference from LeetCode 1004 is that I must delete exactly one element. Therefore, I subtract one from the window length when calculating the answer.

## 3. Step-by-Step Approach

1. Initialize `left = 0` to mark the beginning of the window.
2. Initialize `zeros = 0` to count zeros inside the window.
3. Initialize `longest = 0` to store the maximum valid length after deletion.
4. Move `right` through the array one element at a time.
5. If `nums[right]` is zero, increase `zeros`.
6. If `zeros` becomes greater than one, move `left` forward until the window contains at most one zero.
7. If the element at `nums[left]` is zero while shrinking the window, decrease `zeros`.
8. Calculate the valid length as `right - left`, which is the current window length minus one because exactly one element must be deleted.
9. Update `longest` whenever the calculated length is greater.
10. Return `longest` after processing the entire array.

## 4. Walkthrough on an Example

**Input:**

`nums = [1, 1, 0, 1, 1, 1]`

| `left` | `right` | Current Window | Zeros | Length After Deletion |
|---:|---:|---|---:|---:|
| 0 | 0 | `[1]` | 0 | 0 |
| 0 | 1 | `[1, 1]` | 0 | 1 |
| 0 | 2 | `[1, 1, 0]` | 1 | 2 |
| 0 | 3 | `[1, 1, 0, 1]` | 1 | 3 |
| 0 | 4 | `[1, 1, 0, 1, 1]` | 1 | 4 |
| 0 | 5 | `[1, 1, 0, 1, 1, 1]` | 1 | 5 |

The window contains at most one zero, so I can keep the entire array as my window.

At the end, the window length is `6`. Since I must delete exactly one element, I calculate:

`6 - 1 = 5`

The answer is `5`.

## 5. Complexity

**Time Complexity: O(n)**

I traverse the array once using the `right` pointer. The `left` pointer also only moves forward and never moves backward. Therefore, each element is processed a constant number of times.

**Space Complexity: O(1)**

I only use a few variables: `left`, `right`, `zeros`, and `longest`. I do not create another array or store a separate window.

## 6. Edge Cases

- **All ones:** `[1, 1, 1, 1]` → `3`, because exactly one element must be deleted.
- **All zeros:** `[0, 0, 0]` → `0`, because no ones remain after deletion.
- **Single element:** `[1]` → `0`, because deleting the only element leaves an empty array.
- **Single zero among ones:** `[1, 1, 0, 1, 1]` → `4`, because deleting the zero joins the ones.
- **Multiple zeros:** The window shrinks whenever it contains more than one zero, maintaining the condition needed for the sliding window.

## 7. Attempts and Mistakes

My first attempt was based on the sliding window approach from LeetCode 1004.

I correctly:
- Used `left` and `right` pointers to maintain a window.
- Counted zeros inside the window.
- Shrunk the window whenever it contained more than one zero.
- Tracked the longest window.

The only mistake was calculating the answer using:

`right - left + 1`

This gives the full window length, including the element that must be deleted.

I corrected it to:

`right - left`

This subtracts exactly one from the current window length and satisfies the requirement to delete one element.

**Final Status: Accepted**
