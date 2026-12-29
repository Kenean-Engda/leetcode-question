## 1. Problem in My Own Words

Given an integer array `nums`, determine whether there are three elements at different indices `i`, `j`, and `k` such that `i < j < k` and `nums[i] < nums[j] < nums[k]`. The elements do not need to be next to each other. Return `True` if such a subsequence exists; otherwise, return `False`.

## 2. Key Idea / Pattern

The main idea is to use a greedy approach and track two values, `first` and `second`. Instead of checking every possible combination of three elements, I keep the smallest candidate for the first number and a candidate for the second number. If I encounter a number greater than both, I have found an increasing triplet.

## 3. Step-by-Step Approach

1. Initialize `first` and `second` to positive infinity so that the first encountered numbers can replace them.
2. Traverse the array from left to right using a `for` loop.
3. If the current number is less than or equal to `first`, update `first`.
4. Otherwise, if it is less than or equal to `second`, update `second`.
5. If neither condition is true, the current number is greater than both candidates, so return `True`.
6. If the loop finishes without finding a triplet, return `False`.

## 4. Walkthrough on an Example

For `nums = [2, 1, 5, 0, 4, 6]`, initially both values are infinity. The number 2 becomes `first`, then 1 replaces it because it is smaller. When 5 appears, it becomes `second`. Next, 0 replaces `first`, and 4 replaces `second`. Finally, 6 is greater than both 0 and 4, so the function returns `True`. The triplet is 0, 4, and 6, which appears in the required order.

## 5. Complexity

**Time Complexity: O(n)** because the array is traversed only once, where n is the number of elements.

**Space Complexity: O(1)** because only two variables are used to track the candidates, regardless of the input size.

## 6. Edge Cases

- Arrays with fewer than three elements return `False`.
- A strictly decreasing array does not contain an increasing triplet.
- Equal values do not form a strictly increasing subsequence.
- A triplet can exist even when its elements are not adjacent.
- Negative numbers are handled correctly.

## 7. Attempts and Mistakes

My first attempt counted adjacent descending pairs by checking whether the current number was greater than the next number. This was incorrect because descending pairs do not prove that an increasing triplet exists. For example, `[5, 4, 3, 2, 1]` has several descending pairs but no increasing triplet. I learned that counting comparisons is not enough. The correct approach tracks candidate values while traversing the array in order, allowing the algorithm to identify a valid subsequence without checking every combination.
