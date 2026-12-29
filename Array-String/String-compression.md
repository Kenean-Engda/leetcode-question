## 1. Problem in My Own Words

Given an array of characters, I need to compress consecutive repeating characters. If a character appears once, I keep only the character. If it appears multiple times consecutively, I write the character followed by its repetition count. The compressed result must be stored directly in the original array, and I must return the new length without creating another result array.

## 2. Key Idea / Pattern

The main idea is to use two pointers. The first pointer, `i`, reads the original array and identifies consecutive groups of identical characters. The second pointer, `current_i`, tracks where to write the compressed characters. This allows me to read and modify the same array without using additional storage for the result.

## 3. Step-by-Step Approach

1. Initialize `i` and `current_i` to 0.
2. Use a while loop to continue processing while `i` is less than the array length.
3. Store the current character in `char` and initialize `count` to 0.
4. Use an inner while loop to count consecutive occurrences of the current character. Increase `count` and move `i` forward until a different character is found or the array ends.
5. Write the current character at `chars[current_i]` and increase `current_i`.
6. If the count is greater than 1, convert it to a string and write each digit separately into the array, increasing `current_i` after each digit.
7. Continue until all groups are processed, then return `current_i` as the compressed array length.

## 4. Walkthrough on an Example

For `chars = ["a", "a", "a", "b", "b", "c"]`, the first group contains three consecutive `"a"` characters. I write `"a"` followed by `"3"` into the array. The second group contains two `"b"` characters, so I write `"b"` followed by `"2"`. The final group contains only one `"c"`, so I write only `"c"` without its count.

The first five positions of the modified array become `["a", "3", "b", "2", "c"]`. The remaining positions do not matter because the question only considers the returned length. Therefore, the method returns `5`.

## 5. Complexity

**Time Complexity: O(n)**

The reading pointer `i` moves forward through the original array, visiting each character once. The writing pointer `current_i` also moves forward and writes each compressed character once. Therefore, the total time complexity is O(n), where n is the original array length.

**Space Complexity: O(1)**

The algorithm modifies the original array directly and uses only a fixed number of variables, such as `i`, `current_i`, `char`, and `count`. It does not create another result array, so the extra space complexity is O(1).

## 6. Edge Cases

- **Single character:** If the array contains only one character, it remains unchanged, and the returned length is 1.
- **No repeating characters:** Every character is written once without a count.
- **All characters are identical:** The character is written once, followed by its total count.
- **Count of 10 or more:** The count is converted to a string, and each digit is written separately. For example, a count of 12 is stored as `"1"` and `"2"`.
- **Different consecutive groups:** The same character can appear in separate groups if another character comes between them. Each group must be counted independently.

## 7. Attempts and Mistakes

My first approach used `chars.count(char)` to count repetitions. However, this counts all occurrences of a character in the entire array instead of counting only consecutive occurrences. For example, in `["a", "b", "a", "a"]`, it counts three occurrences of `"a"` even though they belong to two separate groups.

I also considered removing characters from the original array while iterating over it, but modifying a list during iteration can cause elements to be skipped because their indexes shift. I learned to use two pointers instead: one for reading and counting groups and another for writing the compressed result. This helped me solve the problem in O(n) time and O(1) extra space.
