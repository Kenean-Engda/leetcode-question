## 1. Problem in My Own Words

Given an array of integers `nums` and an integer `k`, I need to find the maximum average value among all contiguous subarrays of exactly `k` elements. A contiguous subarray means that the elements must be next to each other in the original array. The goal is to find the group of `k` consecutive elements with the largest sum and divide that sum by `k` to get the maximum average.

## 2. Key Idea / Pattern

The main idea is to use the Sliding Window technique. Instead of calculating the sum of every subarray from scratch, I maintain the sum of the current window and update it as the window moves through the array.

When the window moves one position to the right, I subtract the element that leaves the window and add the new element that enters it. This avoids repeatedly calculating the sum of all `k` elements and makes the solution more efficient.

## 3. Step-by-Step Approach

1. Calculate the sum of the first `k` elements using `sum(nums[:k])` and store it in `current_sum`.
2. Initialize `max_sum` with `current_sum` because the first window is the first maximum sum found.
3. Use a for loop starting from index `k` and continue until the end of the array.
4. For each iteration, update `current_sum` by subtracting the element leaving the window, `nums[i-k]`, and adding the new element entering the window, `nums[i]`.
5. Compare the updated `current_sum` with `max_sum` and keep the larger value using `max()`.
6. Continue moving the window until all possible subarrays have been checked.
7. Finally, divide `max_sum` by `k` to calculate and return the maximum average.

## 4. Walkthrough on an Example

For `nums = [1, 12, -5, -6, 50, 3]` and `k = 4`, I first calculate the sum of the first four elements:

`current_sum = 1 + 12 + (-5) + (-6) = 2`

I initialize `max_sum = 2`.

- First, the window is `[1, 12, -5, -6]`. When it moves right, `1` leaves the window and `50` enters. I update the sum using `2 - 1 + 50 = 51`. Therefore, `current_sum = 51` and `max_sum = 51`.
- Next, the window becomes `[-5, -6, 50, 3]`. The element `12` leaves and `3` enters. I update the sum using `51 - 12 + 3 = 42`. Since 42 is smaller than 51, `max_sum` remains 51.

After checking all possible windows, the maximum sum is 51.

Finally, I divide the maximum sum by `k`:

`51 / 4 = 12.75`

Therefore, the method returns `12.75`.

## 5. Complexity

**Time Complexity: O(n)**

Calculating the sum of the first `k` elements takes O(k) time. Moving the sliding window takes O(n-k) time because each new window is updated using only one subtraction and one addition. Therefore, the overall time complexity is O(n).

**Space Complexity: O(k) auxiliary space**

The expression `nums[:k]` creates a temporary list containing the first `k` elements when calculating the initial sum. Therefore, this implementation uses O(k) temporary space. The remaining variables, such as `current_sum`, `max_sum`, and `i`, use O(1) space.

## 6. Edge Cases

- **When k = 1:** Each element becomes its own subarray. The method returns the largest element in the array.
- **When k equals the array length:** There is only one possible subarray, so the method calculates the average of the entire array.
- **All negative numbers:** The method still works correctly because `max_sum` is initialized using the first window's actual sum rather than zero.
- **Repeated numbers:** The method handles repeated values normally because it calculates the sum of each consecutive window.
- **Negative and positive numbers:** The method works with both positive and negative integers because the sliding window updates the sum correctly.

## 7. Attempts and Mistakes

My first attempt was to generate every possible subarray of length `k`, calculate its sum using `sum(subarray)`, and then divide the sum by `k` to get its average. I also used a variable called `max_average` to keep track of the largest average.

However, this approach caused **Time Limit Exceeded (TLE)** because I recalculated the sum of every subarray from scratch. Each calculation required visiting `k` elements, resulting in O(n × k) time complexity.

I improved my solution by using the Sliding Window technique. Instead of calculating the entire sum again, I subtract the element leaving the window and add the new element entering it. This allows me to update the sum in constant time for each window.

As a result, I reduced the time complexity from O(n × k) to O(n), allowing my solution to pass the submission tests.
