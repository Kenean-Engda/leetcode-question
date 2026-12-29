## 1. Problem in My Own Words

Given two strings, `s` and `t`, determine whether `s` is a subsequence of `t`. This means all characters of `s` must appear in `t` in the same order, but they do not need to be next to each other. Return `True` if `s` is a subsequence of `t`; otherwise, return `False`.

## 2. Key Idea / Pattern

The main idea is to traverse string `s` and search for each character in the remaining part of string `t`. I use a variable called `position` to remember where the next search should begin. This ensures that every character is found after the previously matched character.

## 3. Step-by-Step Approach

1. Initialize `position = 0` to represent the starting position in string `t`.
2. Traverse each character in string `s` using a `for` loop.
3. Use `t[position:]` to get the remaining part of `t`.
4. Check whether the current character exists in that remaining substring.
5. If it exists, use `.index()` to find its position in the remaining substring.
6. Increase `position` by the found index plus one so the next search starts after the matched character.
7. If a character is not found, return `False`.
8. If all characters are found, return `True`.

## 4. Walkthrough on an Example

For `s = "abc"` and `t = "ahbgdc"`, the initial position is 0. First, the character `a` is found at index 0 of the remaining substring, so position becomes 1. Next, `b` is found at index 1 of `"hbgdc"`, so position becomes 3. Finally, `c` is found at index 2 of `"gdc"`, so position becomes 6. Since all characters of `s` were found in the correct order, the function returns `True`.

## 5. Complexity

**Time Complexity: O(n × m)** in the worst case, where n is the length of `s` and m is the length of `t`. This is because slicing and searching are repeated for each character of `s`.

**Space Complexity: O(m)** because slicing creates temporary substrings of `t`.

## 6. Edge Cases

- An empty `s` is always a subsequence of `t`.
- If `s` is longer than `t`, it cannot be a subsequence.
- If a character of `s` does not exist in `t`, return `False`.
- Repeated characters must appear enough times and in the correct order.
- Characters that appear in the wrong order do not form a valid subsequence.

## 7. Attempts and Mistakes

My first attempt checked whether each character existed in `t` using `num in t` and tried to track its position using `t.index(num)`. However, `.index()` always returns the first occurrence, which can cause incorrect results when characters appear multiple times. I also initially compared the index in `s` instead of tracking the position in `t`. I corrected this by searching only the remaining substring using `t[position:]` and updating the position after each successful match. This ensures that characters are matched in the correct order.
