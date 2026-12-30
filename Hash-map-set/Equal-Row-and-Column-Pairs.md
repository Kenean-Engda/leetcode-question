## 23.3.1 Problem in My Own Words

Given an `n x n` matrix, I need to count how many pairs of rows and columns contain exactly the same elements in the same order.

A pair is valid when one complete row is equal to one complete column.

I return the total number of matching pairs.

## 23.3.2 Key Idea / Pattern

The main idea is to compare every row with every column.

I use nested loops to go through all possible row-column combinations.

The important difference between accessing a row and accessing a column is:

- Row: `grid[i]`
- Column: `grid[k][j]` for every row `k`, using the same column index `j`.

I create a temporary list to collect the column elements, then compare it with the current row.

## 23.3.3 Step-by-Step Approach

1. Get the matrix size using `n = len(grid)`.
2. Create a variable called `count` and initialize it to `0`.
3. Use the first loop to select a row using index `i`.
4. Use the second loop to select a column using index `j`.
5. Create an empty list called `column`.
6. Use a third loop with index `k` to collect the elements of the selected column.
7. Access each column element using `grid[k][j]`.
8. Compare the selected row `grid[i]` with the collected column.
9. If they are equal, increase `count` by one.
10. After checking every combination, return `count`.

## 23.3.4 Walkthrough on an Example

**Input:**

```python
grid = [
    [3, 2, 1],
    [1, 7, 6],
    [2, 7, 7]
]
```

**Step 1: Select Row 0**

`grid[0] = [3, 2, 1]`

Compare it with every column:

- Column 0: `[3, 1, 2]`
- Column 1: `[2, 7, 7]`
- Column 2: `[1, 6, 7]`

No match.

**Step 2: Select Row 1**

`grid[1] = [1, 7, 6]`

Compare it with every column.

No match.

**Step 3: Select Row 2**

`grid[2] = [2, 7, 7]`

Compare it with every column:

- Column 0: `[3, 1, 2]`
- Column 1: `[2, 7, 7]` → Match!
- Column 2: `[1, 6, 7]`

We found one matching pair.

**Output:** `1`

## 23.3.5 Complexity

**Time Complexity: O(n³)**

- The first loop selects each row: O(n).
- The second loop selects each column: O(n).
- The third loop collects the column elements: O(n).

Therefore, the total time complexity is O(n × n × n) = O(n³).

**Space Complexity: O(n)**

The temporary `column` list stores up to n elements.

## 23.3.6 Edge Cases

- **1 × 1 matrix:** `[[5]]` returns `1` because its only row and column are equal.
- **No matching pairs:** Returns `0`.
- **Multiple matching pairs:** Counts every matching row-column combination.
- **Identical rows and columns:** Each valid combination is counted separately.

## 23.3.7 Attempts and Mistakes

**Final accepted approach**

I used three nested loops:

- The first loop selects a row.
- The second loop selects a column.
- The third loop extracts the elements of that column.

I then compared the row and column lists directly.

This approach helped me understand how to access rows and columns in a two-dimensional list using Python indexing.
