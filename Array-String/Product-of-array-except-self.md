## 1. Problem in My Own Words

Given an integer array `nums`, I need to create a new array `answer` where each element contains the product of all the elements in the original array except the element at the same index. I cannot use division, and the solution should run in O(n) time with O(1) extra space, excluding the output array.

## 2. Key Idea / Pattern

The main idea is to use prefix and suffix products. A prefix product is the product of all elements to the left of the current index, while a suffix product is the product of all elements to the right. By multiplying these two values, I can get the product of every element except the current one. I use two separate loops to calculate these products efficiently without repeatedly multiplying the same elements or creating additional prefix and suffix arrays.

## 3. Step-by-Step Approach

1. Create an answer list filled with 1s, with the same length as the input array.
2. Initialize a variable `prefix` to 1.
3. Traverse the array from left to right. At each index, store the current prefix in `answer[i]`, then multiply the prefix by `nums[i]` to include the current number for the next index.
4. Initialize a variable `suffix` to 1.
5. Traverse the array from right to left. Multiply `answer[i]` by the current suffix to include the product of all elements to its right.
6. Update the suffix by multiplying it by the current number, so it is ready for the next index.
7. Return the answer list.

## 4. Walkthrough on an Example

For `nums = [1, 2, 3, 4]`, the first loop calculates the prefix products and changes the answer list to `[1, 1, 2, 6]`. These values represent the products of all elements to the left of each index.

The second loop moves from right to left. At index 3, the suffix is 1, so the answer remains 6. At index 2, the suffix is 4, so 2 is multiplied by 4, giving 8. At index 1, the suffix is 12, so 1 is multiplied by 12, giving 12. At index 0, the suffix is 24, so 1 is multiplied by 24, giving 24.

The final answer is `[24, 12, 8, 6]`, which correctly contains the product of all elements except the one at each index.

## 5. Complexity

**Time Complexity: O(n)**

The first loop visits each element once, and the second loop also visits each element once. The total work is approximately 2n operations. Since constant factors are ignored in Big-O notation, the time complexity is O(n).

**Space Complexity: O(1) extra space**

The algorithm uses only a few additional variables, such as `prefix`, `suffix`, and `i`. The answer list is the required output and is excluded from the extra-space calculation. Therefore, the extra space complexity is O(1).

## 6. Edge Cases

- **An array containing one zero:** The product for indices other than the zero becomes zero, while the index containing zero receives the product of all other numbers.
- **An array containing multiple zeros:** Every answer becomes zero because each product except one still contains at least one zero.
- **Negative numbers:** Multiplication works correctly with negative values and produces the appropriate positive or negative result.
- **An array without zeros:** The algorithm calculates the products normally without using division.
- **First and last elements:** The empty prefix or suffix is represented by 1, allowing the algorithm to handle boundary indices correctly.

## 7. Attempts and Mistakes

My first attempt used `math.prod()` on the left and right slices for every index. Although it produced the correct result, it repeatedly calculated products of many elements, resulting in O(n²) time complexity instead of the required O(n).

In my second attempt, I tried to handle the first and last indices using conditional statements, but the conditions were incorrect and made the solution unnecessarily complicated.

I learned that an empty product should be 1, so I do not need special conditions for the first and last elements. I also learned that prefix and suffix products allow me to reuse previous calculations and avoid repeated work. The final solution uses two separate loops, achieves O(n) time, avoids division, and uses O(1) extra space excluding the output array.
