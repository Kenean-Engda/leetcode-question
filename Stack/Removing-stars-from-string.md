## 24.3.1 Problem in My Own Words

Given a string containing lowercase letters and `*` characters, I need to remove all stars.

Whenever I encounter a `*`, I must also remove the closest non-star character to its left.

I need to process the string and return the final string after removing all stars and their corresponding characters.

## 24.3.2 Key Idea / Pattern

The main idea is to use a **Stack** to keep track of characters that haven't been removed.

A Stack follows the LIFO (Last In, First Out) principle.

I use a Python list as my Stack.

- If the current character is not `*`, I add it to the Stack using `append()`.
- If the current character is `*`, I remove the most recently added character using `pop()`.

This works because the most recently added character is the closest character to the left of the star that hasn't already been removed.

## 24.3.3 Step-by-Step Approach

1. Create an empty list called `new_s` to act as my Stack.
2. Loop through every character in the input string.
3. Check whether the current character is different from `*`.
4. If it is not a star, add it to the Stack using `new_s.append(char)`.
5. If it is a star, remove the last character using `new_s.pop()`.
6. After processing all characters, join the remaining characters using `"".join(new_s)`.
7. Return the resulting string.

## 24.3.4 Walkthrough on an Example

**Input:**

`s = "leet**cod*e"`

Initially:

`new_s = []`

Process each character:

- `l`: Add it → `['l']`
- `e`: Add it → `['l', 'e']`
- `e`: Add it → `['l', 'e', 'e']`
- `t`: Add it → `['l', 'e', 'e', 't']`
- `*`: Remove `t` → `['l', 'e', 'e']`
- `*`: Remove the last `e` → `['l', 'e']`
- `c`: Add it → `['l', 'e', 'c']`
- `o`: Add it → `['l', 'e', 'c', 'o']`
- `d`: Add it → `['l', 'e', 'c', 'o', 'd']`
- `*`: Remove `d` → `['l', 'e', 'c', 'o']`
- `e`: Add it → `['l', 'e', 'c', 'o', 'e']`

Final Stack:

`['l', 'e', 'c', 'o', 'e']`

Joining the characters:

`"".join(new_s)`

**Output:** `"lecoe"`

## 24.3.5 Complexity

**Time Complexity: O(n)**

- I visit every character in the string once.
- Each `append()` and `pop()` operation takes O(1) time on average.
- Joining the remaining characters takes O(n).

Therefore, the overall time complexity is O(n).

**Space Complexity: O(n)**

The Stack can store up to n characters in the worst case.

## 24.3.6 Edge Cases

- **No stars:** `"abc"` returns `"abc"`.
- **All characters removed:** `"abc***"` returns `""`.
- **One star:** `"ab*c"` returns `"ac"`.
- **Multiple consecutive stars:** `"leet**"` returns `"le"`.

## 24.3.7 Attempts and Mistakes

**Final accepted approach**

I used a Python list as a Stack.

I initially wondered whether I could use a string instead, but learned that strings are immutable, meaning modifying them creates new strings.

A list is more suitable because it supports efficient `append()` and `pop()` operations.

My solution correctly processes every character and removes the closest available character whenever it encounters a star.
