## 22.3.1 Problem in My Own Words

Given two strings, I need to determine whether I can transform one string into the other using two allowed operations:

1. Swap any two existing characters.
2. Change all occurrences of one existing character into another existing character, and vice versa.

I cannot introduce a completely new character.

I return `True` if the two strings are close; otherwise, I return `False`.

## 22.3.2 Key Idea / Pattern

The main idea is to check two important conditions:

**1. Both strings must contain the same distinct characters.**

I use `set()` to remove duplicates and compare the characters in both strings.

**2. Both strings must have the same character frequencies.**

The frequencies can belong to different characters because the second operation allows us to exchange frequencies between existing characters.

I use dictionaries to count occurrences and `sorted()` to compare the frequency values.

## 22.3.3 Step-by-Step Approach

1. Check whether both strings have the same length and the same distinct characters using:

   `set(word1) == set(word2) and len(word1) == len(word2)`

2. If either condition is false, return `False`.
3. Create two empty dictionaries, `count_word1` and `count_word2`.
4. Loop through `word1` and count how many times each character appears.
5. Loop through `word2` and do the same.
6. Get the frequency values from both dictionaries using `.values()`.
7. Sort both collections using `sorted()`.
8. Compare the sorted frequency lists.
9. If they are equal, return `True`; otherwise, return `False`.

## 22.3.4 Walkthrough on an Example

**Input:**

`word1 = "cabbba"`  
`word2 = "abbccc"`

**Step 1: Check the lengths**

Both strings have 6 characters.

**Step 2: Check the distinct characters**

`set(word1) = {'a', 'b', 'c'}`

`set(word2) = {'a', 'b', 'c'}`

Both sets are equal.

**Step 3: Count character frequencies**

For `word1`:

`count_word1 = {'c': 1, 'a': 2, 'b': 3}`

For `word2`:

`count_word2 = {'a': 1, 'b': 2, 'c': 3}`

**Step 4: Sort the frequencies**

`sorted(count_word1.values()) = [1, 2, 3]`

`sorted(count_word2.values()) = [1, 2, 3]`

**Step 5: Compare**

Both sorted lists are equal.

**Output:** `True`

## 22.3.5 Complexity

**Time Complexity: O(n log n)**

- Checking the lengths and character sets takes O(n).
- Counting character frequencies takes O(n).
- Sorting the frequency lists takes O(k log k), where k is the number of distinct characters.

Therefore, the overall time complexity is O(n + k log k), which is commonly expressed as O(n log n).

**Space Complexity: O(n)**

The dictionaries and sorted frequency lists require additional space proportional to the number of distinct characters.

## 22.3.6 Edge Cases

- **Different lengths:** `"a"` and `"aa"` return `False`.
- **Different characters:** `"abc"` and `"abd"` return `False`.
- **Same characters in different orders:** `"abc"` and `"bca"` return `True`.
- **Same characters but different frequency collections:** `"aabb"` and `"aaab"` return `False`.
- **Identical strings:** `"aabbcc"` and `"aabbcc"` return `True`.

## 22.3.7 Attempts and Mistakes

**First attempt – Checking only character sets and lengths**

I correctly checked whether both strings had the same length and distinct characters, but I still needed to compare their character frequencies.

**Second attempt – Comparing individual frequencies**

I tried checking whether every frequency from the first dictionary existed in the second dictionary.

However, this could miss repeated frequencies because it only checked whether a value existed, not how many times it appeared.

For example:

`[2, 2, 3]` and `[2, 3, 3]`

Every frequency from the first list exists in the second, but the collections are different.

**Third attempt – Sorting and comparing**

I used `sorted()` to sort both frequency collections, but initially checked each value individually.

The final correction was to compare the two sorted lists directly:

`sorted(count_word1.values()) == sorted(count_word2.values())`

This checks both the frequency values and how many times each frequency occurs.

**Final accepted approach**

I combined set comparison, dictionary frequency counting, and sorting to correctly determine whether two strings are close.
