## 1. Problem in My Own Words

Given an array of integers representing vertical lines, find two lines that can form a container holding the maximum amount of water. The width of the container is the distance between the two lines, and its height is limited by the shorter line. Return the maximum possible area.

## 2. Key Idea / Pattern

The main idea is to use two pointers, `left` and `right`, starting at opposite ends of the array. Calculate the area between them and keep track of the maximum area. Then move the pointer pointing to the shorter line because the shorter line limits the water height. Moving it gives us a chance to find a taller line.

## 3. Step-by-Step Approach

1. Initialize `left = 0` and `right = len(height) - 1`.
2. Initialize `max_area = 0` to store the largest area found.
3. Continue while `left < right`.
4. Calculate the width using `right - left`.
5. Calculate the water height using the smaller of `height[left]` and `height[right]`.
6. Multiply the width by the water height to get the current area.
7. Update `max_area` if the current area is larger.
8. If the left height is smaller, move `left` one position forward. Otherwise, move `right` one position backward.
9. Return `max_area` after the loop finishes.

## 4. Walkthrough on an Example

For `height = [1, 8, 6, 2, 5, 4, 8, 3, 7]`, the pointers initially start at indices 0 and 8. Their heights are 1 and 7, so the area is 8 × 1 = 8. Since the left height is smaller, move the left pointer forward. When the pointers reach indices 1 and 8, their heights are 8 and 7. The width is 7, and the area is 7 × 7 = 49. This becomes the maximum area. The algorithm continues checking possible containers and keeps the largest area. The final answer is 49.

## 5. Complexity

**Time Complexity: O(n)** because each pointer moves toward the other at most once, so the array is traversed in linear time.

**Space Complexity: O(1)** because only a fixed number of variables are used, regardless of the array size.

## 6. Edge Cases

- An array with fewer than two elements cannot form a container.
- If both heights are equal, the right pointer is moved.
- If one height is zero, the corresponding area is zero.
- If the array contains increasing or decreasing heights, the algorithm still works.
- The maximum area may come from lines that are not the tallest in the array.

## 7. Attempts and Mistakes

My first attempt tried to find the largest and second-largest heights in the array. However, this was incorrect because the maximum area depends on both the height and the distance between the lines. I learned that choosing the tallest lines does not necessarily produce the largest container. I then used two pointers starting at opposite ends, calculated the area at each step, and moved the pointer at the shorter height. This approach finds the maximum area efficiently without checking every possible pair.
