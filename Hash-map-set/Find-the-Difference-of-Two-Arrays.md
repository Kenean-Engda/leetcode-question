## 1 Problem in My Own Words

I am given two integer arrays, `nums1` and `nums2`.

My task is to find which distinct numbers exist in the first array but not in the second array, and which distinct numbers exist in the second array but not in the first array.

I need to return a list containing two lists:

- The first list contains numbers that exist in `nums1` but not in `nums2`.
- The second list contains numbers that exist in `nums2` but not in `nums1`.

For example:

`nums1 = [1, 2, 3]`

`nums2 = [2, 4, 6]`

The number `2` exists in both arrays, so I exclude it.

The numbers `1` and `3` exist only in `nums1`, while `4` and `6` exist only in `nums2`.

Therefore, the output is:

`[[1, 3], [4, 6]]`

## 2 Key Idea / Pattern

I use **Hash Sets** and the **Set Difference** operation.

A set stores only unique elements, which is useful because the problem asks for distinct numbers.

First, I convert both arrays into sets:

`set_nums1 = set(nums1)`

`set_nums2 = set(nums2)`

Then I use the set difference operator `-`.

- `set_nums1 - set_nums2` gives me elements that exist in the first set but not in the second.
- `set_nums2 - set_nums1` gives me elements that exist in the second set but not in the first.

Finally, I convert both results into lists because the problem requires a list of two lists.

## 3 Step-by-Step Approach

1. Convert `nums1` into a set called `set_nums1`.
2. Convert `nums2` into a set called `set_nums2`.
3. Use `set_nums1 - set_nums2` to find distinct numbers that exist only in the first array.
4. Use `set_nums2 - set_nums1` to find distinct numbers that exist only in the second array.
5. Convert both set differences into lists using `list()`.
6. Return the two lists inside another list.

## 4 Walkthrough on an Example

**Input:**

`nums1 = [1, 2, 3]`

`nums2 = [2, 4, 6]`

**Step 1: Convert both arrays into sets.**

`set_nums1 = {1, 2, 3}`

`set_nums2 = {2, 4, 6}`

**Step 2: Find elements in the first set but not in the second.**

`set_nums1 - set_nums2`

The number `2` exists in both sets, so it is excluded.

The result is:

`{1, 3}`

**Step 3: Find elements in the second set but not in the first.**

`set_nums2 - set_nums1`

The number `2` exists in both sets, so it is excluded.

The result is:

`{4, 6}`

**Step 4: Convert the sets into lists and return them.**

`[[1, 3], [4, 6]]`

This is our final answer.

## 5 Complexity

**Time Complexity: O(n + m)**

Converting `nums1` and `nums2` into sets takes O(n + m) expected time, where `n` is the length of `nums1` and `m` is the length of `nums2`.

The set difference operations also take O(n + m) expected time overall.

Therefore, the overall time complexity is O(n + m).

**Space Complexity: O(n + m)**

I create two sets to store the unique elements from both arrays. I also create the result lists.

Therefore, the overall space complexity is O(n + m).

## 6 Edge Cases

- **No common elements:** `[1, 2]` and `[3, 4]` → `[[1, 2], [3, 4]]`.
- **All elements are common:** `[1, 2]` and `[1, 2]` → `[[], []]`.
- **Duplicate elements:** `[1, 1, 2, 2]` and `[2, 2, 3, 3]` → `[[1], [3]]`, because sets automatically remove duplicates.
- **One array is empty:** `[]` and `[1, 2]` → `[[], [1, 2]]`.

## 7 Attempts and Mistakes

My first attempt correctly used the set difference operation:

`set_nums1 - set_nums2`

and:

`set_nums2 - set_nums1`

However, I initialized both sets as empty:

`set_nums1 = set()`

`set_nums2 = set()`

I forgot to insert the elements from the input arrays into those sets. Therefore, both set difference operations returned empty sets.

I corrected this by converting the input arrays directly into sets:

`set_nums1 = set(nums1)`

`set_nums2 = set(nums2)`

After that, my original set difference approach worked correctly.
