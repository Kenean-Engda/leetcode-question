## 21.3.1 Problem in My Own Words

Given an array of integers, I need to check whether every distinct number appears a unique number of times.

If two different numbers have the same frequency, I return `False`. Otherwise, I return `True`.

## 21.3.2 Key Idea / Pattern

The main idea is to use a **Hash Map (Dictionary)** to count the occurrences of each number and a **Hash Set** to check whether any frequency is repeated.

- Dictionary (`dict`): Stores each number and its frequency.
- Set (`set`): Stores frequencies that have already appeared.

A set is useful because it only stores unique values.

## 21.3.3 Step-by-Step Approach

1. Create an empty dictionary called `count` to store the frequency of each number.
2. Create an empty set called `seen` to store frequencies we have already encountered.
3. Loop through the array and count each number using:

   `count[num] = count.get(num, 0) + 1`

4. Loop through the dictionary's values using `count.values()` to access the frequencies.
5. Check whether the current frequency already exists in `seen`.
6. If it exists, return `False` because the frequency is repeated.
7. Otherwise, add the frequency to `seen`.
8. If the loop finishes without finding a duplicate, return `True`.

## 21.3.4 Walkthrough on an Example

**Input:**

`arr = [1, 2, 2, 1, 1, 3]`

**Step 1: Count the occurrences**

After the first loop:

`count = {1: 3, 2: 2, 3: 1}`

**Step 2: Check the frequencies**

The frequencies are `[3, 2, 1]`.

- Frequency `3`: Not in `seen`, so add it.
- Frequency `2`: Not in `seen`, so add it.
- Frequency `1`: Not in `seen`, so add it.

Now:

`seen = {1, 2, 3}`

No frequency was repeated, so the function returns `True`.

**Output:** `True`

## 21.3.5 Complexity

**Time Complexity: O(n)**

- Counting occurrences takes O(n).
- Checking the frequencies takes O(n) in the worst case.
- Dictionary and set lookups take O(1) on average.

Therefore, the overall time complexity is O(n).

**Space Complexity: O(n)**

- The dictionary stores the distinct numbers and their frequencies.
- The set stores the unique frequencies.

In the worst case, both can contain up to n elements.

## 21.3.6 Edge Cases

- **Empty array:** Returns `True` because there are no repeated frequencies.
- **One element:** Returns `True` because its frequency is unique.
- **Same number repeated:** `[5, 5, 5]` returns `True` because only one frequency exists.
- **Different numbers with the same frequency:** `[1, 2]` returns `False` because both appear once.

## 21.3.7 Attempts and Mistakes

**First attempt – Dictionary**

I initially tried to compare the number with its dictionary value. However, I was storing the number itself instead of counting its occurrences.

**Second attempt – Set of original numbers**

I tried converting the original array into a set and comparing the lengths. This only checks whether the original numbers are duplicated, not whether their frequencies are unique.

**Third attempt – Comparing with the previous frequency**

I used a variable called `v_p` to remember the previous frequency. However, this only detects consecutive repeated frequencies and can miss duplicates that appeared earlier.

**Final accepted approach**

I used a dictionary to count occurrences and a set called `seen` to remember all frequencies that have already appeared. This correctly detects any repeated frequency.
