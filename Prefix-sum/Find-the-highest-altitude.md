## 1. Problem in My Own Words

I am given an array called `gain`, where each element represents the change in altitude between two consecutive points.

The biker starts at altitude `0`. My task is to calculate the altitude after every change and return the highest altitude reached during the entire trip.

For example:

`gain = [-5, 1, 5, 0, -7]`

The biker starts at `0`:

- After `-5`, the altitude becomes `-5`.
- After `1`, the altitude becomes `-4`.
- After `5`, the altitude becomes `1`.
- After `0`, the altitude remains `1`.
- After `-7`, the altitude becomes `-6`.

The highest altitude reached is `1`, so I return `1`.

## 2. Key Idea / Pattern

I use the **Prefix Sum** pattern.

Prefix sum means keeping a running total as I move through an array. Instead of calculating each altitude independently, I add the current gain to the previous altitude.

I use two variables:

- `points`: Stores my current altitude. Every time I encounter a new gain, I add it to this variable.
- `highest`: Stores the highest altitude reached so far.

After updating `points`, I compare it with `highest`. If the current altitude is greater, I update `highest`.

I initialize `highest = 0` because the biker starts at altitude `0`, and the starting altitude must also be considered when finding the maximum.

## 3. Step-by-Step Approach

1. Initialize `highest = 0` to store the highest altitude reached.
2. Initialize `points = 0` because the biker starts at altitude zero.
3. Loop through every element in the `gain` array.
4. Add the current gain to `points` to calculate the new altitude.
5. Compare `points` with `highest`.
6. If `points` is greater than `highest`, update `highest = points`.
7. Continue until all altitude changes have been processed.
8. Return `highest`.

## 4. Walkthrough on an Example

**Input:**

`gain = [-5, 1, 5, 0, -7]`

Initially:

- `points = 0`
- `highest = 0`

**Step 1:** First gain is `-5`.

`points = 0 + (-5) = -5`

Since `-5` is not greater than `0`, `highest` remains `0`.

**Step 2:** Second gain is `1`.

`points = -5 + 1 = -4`

Since `-4` is not greater than `0`, `highest` remains `0`.

**Step 3:** Third gain is `5`.

`points = -4 + 5 = 1`

Since `1` is greater than `0`, I update:

`highest = 1`

**Step 4:** Fourth gain is `0`.

`points = 1 + 0 = 1`

Since `1` is not greater than the current highest altitude, `highest` remains `1`.

**Step 5:** Fifth gain is `-7`.

`points = 1 + (-7) = -6`

Since `-6` is not greater than `1`, `highest` remains `1`.

The final answer is `1`.

## 5. Complexity

**Time Complexity: O(n)**

I loop through the `gain` array exactly once. For each element, I perform a constant number of operations: addition and comparison. Therefore, the time complexity is O(n), where n is the length of the array.

**Space Complexity: O(1)**

I only use two variables, `points` and `highest`, regardless of the size of the input array. I do not create another array to store the prefix sums.

## 6. Edge Cases

- **All negative gains:** `[-5, -2, -3]` → `0`, because the biker starts at altitude zero, which is the highest point.
- **All positive gains:** `[1, 2, 3]` → `6`, because the altitude keeps increasing.
- **No altitude change:** `[0, 0, 0]` → `0`, because the altitude remains zero.
- **Mixed positive and negative gains:** `[-5, 1, 5, 0, -7]` → `1`, because the highest altitude occurs before the final point.

## 7. Attempts and Mistakes

My first attempt correctly used the prefix sum approach. I used `points` to calculate the running altitude and `highest` to track the maximum altitude.

However, I made two mistakes:

**Mistake 1: Incorrect initialization**

I wrote:

`highest = float(-inf)`

Python does not recognize `inf` as a predefined variable. I could have written `float("-inf")`, but initializing `highest = 0` is better because the biker starts at altitude zero.

**Mistake 2: Returning the wrong variable**

I initially wrote:

`return points`

However, `points` represents the final altitude, not the highest altitude reached during the trip.

I corrected it to:

`return highest`

This ensures that I return the maximum altitude rather than the final altitude.

**Final Status: Accepted**
