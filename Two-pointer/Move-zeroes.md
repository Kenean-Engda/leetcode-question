## 1. Problem in My Own Words

Given an integer array `nums`, move all zeros to the end of the array while maintaining the original order of the non-zero elements. The array must be modified in place without creating another copy of the array.

## 2. Key Idea / Pattern

The main idea is to use a position variable to track where the next non-zero number should be placed. I traverse the array and move every non-zero number toward the beginning. After that, I fill the remaining positions with zeros.

## 3. Step-by-Step Approach

1. Count the number of zeros in the array using `nums.count(0)`.
2. Initialize `position = 0` to track where the next non-zero number should be placed.
3. Traverse the array using a `for` loop.
4. If the current number is not zero, assign it to `nums[position]`.
5. Increment `position` after placing each non-zero number.
6. After the loop, replace the remaining positions starting from `position` with zeros using slicing.
7. The original array is modified in place.

## 4. Walkthrough on an Example

For `nums = [0, 1, 0, 3, 12]`, the number of zeros is 2, and the initial position is 0. The first number is zero, so it is skipped. The number 1 is placed at index 0, and position becomes 1. The next zero is skipped. Then 3 is placed at index 1, and 12 is placed at index 2. The array temporarily becomes `[1, 3, 12, 3, 12]`. Finally, the remaining positions are replaced with two zeros, producing `[1, 3, 12, 0, 0]`.

## 5. Complexity

**Time Complexity: O(n)** because counting zeros, traversing the array, and filling the remaining positions each take linear time.

**Space Complexity: O(n)** because `[0] * count` creates a temporary list containing the zeros.

## 6. Edge Cases

- An array containing only zeros remains unchanged.
- An array containing no zeros remains unchanged.
- An array containing only one element is handled correctly.
- An array with zeros at the beginning, middle, or end is handled correctly.
- The relative order of all non-zero elements is preserved.

## 7. Attempts and Mistakes

My first attempt used `pop()` and `append()` while iterating through the list. This could skip elements because modifying a list changes its indices. I then tried using `insert()` and `pop()`, but `insert()` adds a new element instead of replacing an existing one. I learned to use index assignment (`nums[position] = num`) to move non-zero elements without changing the list length. I also initially forgot to increment `position` and used the wrong starting index when filling the remaining positions with zeros. After correcting these mistakes, my solution was accepted.
