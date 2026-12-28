## 1. Problem in My Own Words
We are given a string and need to reverse only the vowels in it while keeping all consonants and other characters in their original positions. Vowels include both lowercase and uppercase `a, e, i, o, u`. The function should return the modified string.

## 2. Key Idea / Pattern
The main idea is to collect all vowels and their original indices. Then reverse the collected vowels and place them back at their original vowel positions. Converting the string into a list allows us to modify individual characters because Python strings are immutable.

## 3. Step-by-Step Approach
1. Create an empty list to store vowels and another list to store their indices.
2. Convert the input string into a list of characters so it can be modified.
3. Traverse the original string using `enumerate()` to get each character and its index.
4. If the character is a vowel, add it to the vowel list and store its index.
5. Reverse the vowel list.
6. Traverse the reversed vowels and replace the characters at their saved indices.
7. Join the character list into a string and return it.

## 4. Walkthrough
For `s = "hello"`, the vowels are `["e", "o"]` and their indices are `[1, 4]`. After reversing the vowel list, it becomes `["o", "e"]`. We replace the character at index 1 with `"o"` and the character at index 4 with `"e"`. The modified string becomes `"holle"`, which is the expected result.

## 5. Complexity
**Time Complexity: O(n)** because we traverse the string to collect vowels and indices, reverse the vowel list, and replace the vowel positions. Each operation takes linear time at most.

**Space Complexity: O(n)** because the character list, vowel list, and index list can grow proportionally to the input string length.

## 6. Edge Cases
- If the string contains no vowels, it remains unchanged.
- If the string contains only one vowel, the result remains the same.
- Uppercase vowels must also be recognized.
- Vowels may appear at the beginning or end of the string.
- An empty string should return an empty string.

## 7. Attempts and Mistakes
In my first attempt, I collected the vowels but returned only the vowel string instead of the original string with reversed vowels. In my next attempt, I stored vowels and their indices, but I was unsure how to put the reversed vowels back into the original string. I learned that strings are immutable in Python, so I converted the string into a list of characters and replaced the vowels using their saved indices. I also encountered an `UnboundLocalError` because I used `list` as a variable name, which shadowed Python's built-in `list()` function. Renaming it to `vowel_list` fixed the issue.
