## 1. Problem in My Own Words

Given a string `s` and an integer `k`, I need to find the maximum number of vowels in any contiguous substring of exactly `k` characters. A contiguous substring means that the characters must be next to each other in the original string. The vowels are `a`, `e`, `i`, `o`, and `u`. The goal is to examine all possible substrings of length `k` and return the highest number of vowels found in any of them.

## 2. Key Idea / Pattern

The main idea is to use the Fixed-Size Sliding Window technique. Instead of counting the vowels in every substring from scratch, I maintain a running count of vowels in the current window.

First, I count the vowels in the initial window of size `k`. Then, whenever the window moves one position to the right, I subtract 1 if the character leaving the window is a vowel and add 1 if the new character entering the window is a vowel. This allows me to update the vowel count without checking all the characters in the window again.

By maintaining the current vowel count and updating the maximum count after each movement, I can solve the problem efficiently.

## 3. Step-by-Step Approach

1. Create a list containing the five vowels: `a`, `e`, `i`, `o`, and `u`.
2. Initialize `num_v = 0` to keep track of the number of vowels in the current window.
3. Use a for loop from index `0` to `k-1` to examine the first window of size `k`.
4. For each character, check whether it is in the vowel list. If it is a vowel, increment `num_v` by 1.
5. Initialize `max_num_v` with `num_v` because the first window is the first maximum found.
6. Start another for loop from index `k` until the end of the string to slide the window.
7. For each iteration, check the character leaving the window at index `i-k`. If it is a vowel, subtract 1 from `num_v`.
8. Check the new character entering the window at index `i`. If it is a vowel, add 1 to `num_v`.
9. Update `max_num_v` using `max()` to keep the highest vowel count found so far.
10. Continue sliding the window until all possible substrings have been examined.
11. Finally, return `max_num_v`.

## 4. Walkthrough on an Example

For `s = "abciiidef"` and `k = 3`, I first calculate the number of vowels in the first window of size 3.

Initial window: `"abc"`

- `a` is a vowel, so `num_v = 1`.
- `b` is not a vowel.
- `c` is not a vowel.

Therefore:

`num_v = 1`

I initialize `max_num_v = 1`.

Now, I move the window one position to the right each time.

- **First movement:** The window becomes `"bci"`. The character `a` leaves the window, so I subtract 1. The character `i` enters, so I add 1. Therefore, `num_v = 1` and `max_num_v = 1`.
- **Second movement:** The window becomes `"cii"`. The character `b` leaves, but it is not a vowel, so the count remains unchanged. The character `i` enters, so I add 1. Therefore, `num_v = 2` and `max_num_v = 2`.
- **Third movement:** The window becomes `"iii"`. The character `c` leaves, so the count remains unchanged. The character `i` enters, so I add 1. Therefore, `num_v = 3` and `max_num_v = 3`.
- **Fourth movement:** The window becomes `"iid"`. The character `i` leaves, so I subtract 1. The character `d` enters, but it is not a vowel. Therefore, `num_v = 2` and `max_num_v = 3`.
- **Fifth movement:** The window becomes `"ide"`. The character `i` leaves, so I subtract 1. The character `e` enters, so I add 1. Therefore, `num_v = 2` and `max_num_v = 3`.
- **Sixth movement:** The window becomes `"def"`. The character `i` leaves, so I subtract 1. The character `f` enters, but it is not a vowel. Therefore, `num_v = 1` and `max_num_v = 3`.

After checking all possible windows, the maximum number of vowels found is 3.

Therefore, the method returns:

`3`

## 5. Complexity

**Time Complexity: O(n)**

Counting the vowels in the first window takes O(k) time. Moving the sliding window through the remaining string takes O(n-k) time because each movement requires checking only two characters: the character leaving the window and the character entering it. Therefore, the overall time complexity is O(n).

**Space Complexity: O(1) auxiliary space**

The vowel list contains only five fixed elements, and the remaining variables, such as `num_v`, `max_num_v`, and `i`, use constant space. No additional data structure grows with the input size. Therefore, the auxiliary space complexity is O(1).

## 6. Edge Cases

- **When k = 1:** Each character becomes its own substring. The method returns 1 if at least one character is a vowel; otherwise, it returns 0.
- **When k equals the string length:** There is only one possible substring, so the method counts all the vowels in the entire string.
- **No vowels in the string:** The method returns 0 because no window contains a vowel.
- **All vowels in the string:** The method returns `k` because every window contains exactly `k` vowels.
- **Repeated vowels:** The method counts every vowel occurrence, including repeated vowels such as `"iii"`, correctly.

## 7. Attempts and Mistakes

My first attempt was to generate every possible substring of length `k` using slicing and count the vowels in each substring. However, I initially tried checking whether each vowel existed in the current substring using `if v in current`. This only counted the different vowel types present, rather than the total number of vowel occurrences. For example, `"iii"` would be counted as having only one vowel instead of three.

I corrected this by using `current.count(v)` to count the actual occurrences of each vowel in the current substring. This gave me the correct result, and my solution was Accepted. However, this approach repeatedly counted all the vowels in every window, resulting in O(n × k) time complexity.

I then optimized my solution using the Sliding Window technique. Instead of recalculating the vowel count for every substring, I counted the vowels in the first window and updated the count as the window moved. I subtracted the outgoing character if it was a vowel and added the incoming character if it was a vowel.

As a result, I reduced the time complexity from O(n × k) to O(n), and the optimized solution was also Accepted.
