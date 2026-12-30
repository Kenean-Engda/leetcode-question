## 1. Problem in My Own Words

I am given an integer array called `nums`, and I need to find its pivot index.

A pivot index is an index where the sum of all elements strictly to its left is equal to the sum of all elements strictly to its right.

The pivot element itself is not included in either sum.

If there are multiple pivot indices, I must return the leftmost one. If no pivot index exists, I return `-1`.

For example:

`nums = [1, 7, 3, 6, 5, 6]`

The pivot index is `3` because:

- Left sum: `1 + 7 + 3 = 11`
- Pivot element: `6` (excluded)
- Right sum: `5 + 6 = 11`

Since both sums are equal, I return `3`.

## 2. Key Idea / Pattern

I use the **Prefix Sum** pattern to avoid calculating the left and right sums separately for every index.

First, I calculate the total sum of the array using:

`total = sum(nums)`

Then I maintain a variable called `left_sum`, which stores the sum of all elements before the current index.

Instead of calculating the right sum using another loop or slicing, I use this formula:

`right_sum = total - left_sum - num`

This works because the total sum contains three parts:

- The left sum.
- The current element (pivot).
- The right sum.

By subtracting the left sum and the current element from the total, I get the right sum.

I compare `left_sum` and `right_sum`. If they are equal, I return the current index.

If they are not equal, I add the current element to `left_sum` before moving to the next index.

## 3. Step-by-Step Approach

1. Calculate the total sum of the array using `sum(nums)`.
2. Initialize `left_sum = 0` because there are no elements to the left of the first index.
3. Loop through the array using `enumerate()` to get both the index and current element.
4. Calculate the right sum using `total - left_sum - num`.
5. Compare `left_sum` with `right_sum`.
6. If both sums are equal, return the current index because we have found the pivot.
7. If they are not equal, add the current element to `left_sum` so it becomes part of the left side for the next iteration.
8. Continue until all elements have been checked.
9. If no pivot index is found, return `-1`.

## 4. Walkthrough on an Example

**Input:**

`nums = [1, 7, 3, 6, 5, 6]`

First, calculate the total sum:

`total = 1 + 7 + 3 + 6 + 5 + 6 = 28`

Initialize:

- `left_sum = 0`

**Step 1: Index 0**

Current element: `1`

Calculate the right sum:

`right_sum = 28 - 0 - 1 = 27`

- Left sum = `0`
- Right sum = `27`

They are not equal, so update:

`left_sum = 0 + 1 = 1`

**Step 2: Index 1**

Current element: `7`

Calculate the right sum:

`right_sum = 28 - 1 - 7 = 20`

- Left sum = `1`
- Right sum = `20`

They are not equal, so update:

`left_sum = 1 + 7 = 8`

**Step 3: Index 2**

Current element: `3`

Calculate the right sum:

`right_sum = 28 - 8 - 3 = 17`

- Left sum = `8`
- Right sum = `17`

They are not equal, so update:

`left_sum = 8 + 3 = 11`

**Step 4: Index 3**

Current element: `6`

Calculate the right sum:

`right_sum = 28 - 11 - 6 = 11`

- Left sum = `11`
- Right sum = `11`

Both sums are equal, so we have found the pivot index.

Return:

`3`

We stop here because the problem asks for the leftmost pivot index.

## 5. Complexity

**Time Complexity: O(n)**

First, I calculate the total sum using `sum(nums)`, which takes O(n) time because Python needs to visit every element.

Then I loop through the array once, which also takes O(n) time.

Therefore, the overall time complexity is O(n).

**Space Complexity: O(1)**

I only use a few variables: `total`, `left_sum`, `right_sum`, `i`, and `num`.

I do not create another array or store additional elements, so the auxiliary space complexity is O(1).

## 6. Edge Cases

- **Pivot at the beginning:** `[2, 1, -1]` → `0`, because the left sum is `0` and the right sum is also `0`.
- **Pivot at the end:** `[1, -1, 2]` → `2`, because the left sum is `0` and there are no elements on the right.
- **No pivot index:** `[1, 2, 3]` → `-1`, because no index has equal left and right sums.
- **Multiple pivot indices:** The algorithm returns the first valid index because it immediately returns when it finds a pivot.
- **Negative numbers:** The formula still works because it uses the total sum and correctly accounts for negative values.

## 7. Attempts and Mistakes

My first attempt used `sum()` to calculate the left and right sums separately for every index.

My original condition was:

`sum(nums[0:i]) == sum(nums[i+1:])`

This correctly checked whether the left and right sums were equal.

However, I made two mistakes:

**Mistake 1: Unnecessary special condition**

I initially added a separate condition for the first and last indices. This was unnecessary because the slicing approach already handled empty left and right sides correctly.

**Mistake 2: Returning the wrong pivot**

I initially continued checking every index and updated the `pivot` variable whenever I found a valid index. This could return the rightmost pivot instead of the leftmost one.

I corrected this by returning the index immediately when I found a valid pivot.

**Optimization:**

My first approach repeatedly calculated sums using slicing, which takes O(n²) time overall in the worst case.

I improved it using Prefix Sum:

`right_sum = total - left_sum - num`

This allowed me to calculate the right sum in constant time during each iteration.

The optimized solution takes O(n) time and O(1) auxiliary space.

**Final Status: Accepted**
