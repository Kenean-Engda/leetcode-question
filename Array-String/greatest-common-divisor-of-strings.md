## 1. Problem in My Own Words

Given two strings, I need to find the largest string that can be repeated multiple times to form both strings exactly. If no common repeating string exists, I return an empty string.

## 2. Key Idea / Pattern

The solution uses String Manipulation and Mathematical GCD.

If two strings share the same repeating pattern, concatenating them in either order should produce the same result. I then use the GCD of their lengths to determine the length of the largest common repeating string.

## 3. Step-by-Step Approach

1. Concatenate `str1 + str2` and `str2 + str1`.
2. If the results are different, return an empty string because they do not share a common repeating pattern.
3. Use `math.gcd()` to find the greatest common divisor of the two string lengths.
4. Return the prefix of `str1` whose length equals the calculated GCD.

## 4. Walkthrough on an Example

Given `str1 = "ABCABC"` and `str2 = "ABC"`.

First, I concatenate the strings in both orders. Both produce `"ABCABCABC"`, so they share a repeating pattern.

Next, I calculate the GCD of their lengths, which are 6 and 3. The GCD is 3.

Finally, I take the first 3 characters of `str1`, which gives `"ABC"`.

The final output is `"ABC"`.

## 5. Complexity Analysis

Let `m` and `n` be the lengths of the two strings.

**Time Complexity: O(m+n)**

The two concatenations and comparison process up to m+n characters. Calculating the GCD of the lengths takes O(log(min(m,n))) time, and slicing the result takes up to O(min(m,n)) time. Therefore, the overall time complexity is O(m+n).

**Space Complexity: O(m+n)**

The concatenated strings require space proportional to the combined input lengths. The returned substring also requires space proportional to its length.

## 6. Edge Cases

- Both strings have the same pattern: `"ABCABC"`, `"ABC"` → `"ABC"`
- Different lengths with a common pattern: `"ABABAB"`, `"ABAB"` → `"AB"`
- No common pattern: `"LEET"`, `"CODE"` → `""`
- Identical strings: `"ABC"`, `"ABC"` → `"ABC"`
- One string is empty: `""`, `"ABC"` → `""`

The concatenation check ensures that only strings sharing a common repeating pattern proceed to the GCD calculation.

## 7. Attempts and Mistakes

My accepted solution uses string concatenation to check whether both strings share the same repeating pattern, then uses the mathematical GCD of their lengths to find the largest possible common repeating substring.
