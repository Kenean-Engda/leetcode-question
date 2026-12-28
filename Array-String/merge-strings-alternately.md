## 1. Problem in my own words

Given two strings, I need to create a new string by taking one character from the first string, followed by one character from the second string, repeating this process alternately. If one string finishes before the other, I append all the remaining characters from the longer string to the end of the result.

## 2. Key idea / pattern

The main technique used in this solution is **Two Pointers**. I created two pointers, `w1` and `w2`, to keep track of the positions of the characters I need to access. The first pointer, `w1`, starts at index 0 and tracks the characters belonging to `word1`. The second pointer, `w2`, starts at `len(word1)` because I first combined both words into `mergedword`, so this is where the second word begins in the combined string. The first pointer is limited by the length of `word1`, while the second pointer is limited by the length of `mergedword`.

## 3. Step-by-step approach

1. Combine `word1` and `word2` into a single string called `mergedword`.
2. Initialize `w1 = 0` to track the characters from the first word.
3. Initialize `w2 = len(word1)` to track the characters from the second word in the combined string.
4. Create an empty string called `result` to store the merged characters.
5. Use a `while` loop with `or` so that the loop continues as long as at least one word has remaining characters.
6. Check whether `w1` is within the length of `word1`. If true, append the character at `mergedword[w1]` to `result` and increment `w1`.
7. Independently check whether `w2` is within the length of `mergedword`. If true, append the character at `mergedword[w2]` to `result` and increment `w2`.
8. Return `result` after both words have been completely processed.

## 4. Walkthrough on an example

Given:

- `word1 = "ab"`
- `word2 = "pqr"`
- `mergedword = "abpqr"`

Initial values:

- `w1 = 0`
- `w2 = 2`
- `result = ""`

1. Iteration 1: Take a from word1 and p from word2. Result: ap
2. Iteration 2: Take b from word1 and q from word2. Result: apbq
3. Iteration 3: Nothing left in word1 (—); take r from word2. Result: apbqr

**Final output:** `"apbqr"`

## 5. Complexity

Let `m` be the length of `word1` and `n` be the length of `word2`.

- **Time Complexity: O((m + n)²)** — The initial concatenation takes O(m + n), and the loop runs O(m + n) times. However, since strings are immutable in Python, repeatedly using `result += character` can create new strings and copy the existing characters each time. This makes the total time complexity quadratic.

- **Space Complexity: O(m + n)** — The `mergedword` variable stores both input strings, and `result` stores the final merged string. Both require space proportional to the combined length of the input strings.

## 6. Edge cases

I considered the following edge cases to check whether the solution works with different input lengths:

1. **Both strings have equal lengths:** `word1 = "ab"`, `word2 = "pq"` → `"apbq"`.
2. **First string is longer:** `word1 = "abcd"`, `word2 = "pq"` → `"apbqcd"`.
3. **Second string is longer:** `word1 = "ab"`, `word2 = "pqrs"` → `"apbqrs"`.
4. **One string is empty:** `word1 = ""`, `word2 = "abc"` → `"abc"`.
5. **Both strings are empty:** `word1 = ""`, `word2 = ""` → `""`.

The solution handles these cases because the `while` loop continues as long as at least one string has remaining characters. The two independent `if` statements ensure that the remaining characters are appended even when the other string has finished.

## 7. Attempts and mistakes

During my first attempt, I mistakenly used `<=` instead of `<` in the conditions of both `if` statements. This was incorrect because Python string indexes start at 0, so the last valid index is `len(string) - 1`. Using `<=` could allow the pointer to access an index outside the valid range and cause an `IndexError`. I corrected the conditions by using `<` to ensure that characters are accessed only when their indexes are within the valid range.
