## 28.3.1 Problem in My Own Words

I am given a string containing two types of senators: `R` (Radiant) and `D` (Dire). Each senator gets a turn in the order they appear and can ban one senator from the opposing party. The process continues until only one party remains. I need to return `"Radiant"` or `"Dire"`.

## 28.3.2 Key Idea / Pattern

Use two queues to simulate the senators' turns:

- `R` stores the indices of Radiant senators.
- `D` stores the indices of Dire senators.

We store indices instead of just letters because the smaller index determines who acts first. When a senator survives a round, their next turn is placed after the current round by adding the original string length to their index.

## 28.3.3 Step-by-Step Approach

1. Import `deque` and create two empty queues.
2. Use `enumerate()` to visit each senator and store their index in the appropriate queue.
3. Continue while both queues contain senators.
4. Compare the first indices:
   - If `R[0] < D[0]`, Radiant acts first.
   - Otherwise, Dire acts first.
5. Remove the acting senator and the first opposing senator because they have been banned.
6. Add the surviving senator's next-turn index (`old_index + len(senate)`) to their queue. This places them at the end of the next round.
7. When one queue becomes empty, return the name of the party that remains.

## 28.3.4 Walkthrough on an Example

**Input:**

```python
senate = "RRDDD"
```

First, store the indices of each party:

```python
R = [0, 1]
D = [2, 3, 4]
```

The original string length is `5`.

**Turn 1:** Radiant acts because `0 < 2`. It bans Dire at index `2` and returns at index `0 + 5 = 5`.

```python
R = [1, 5]
D = [3, 4]
```

**Turn 2:** Radiant acts because `1 < 3`. It bans Dire at index `3` and returns at index `1 + 5 = 6`.

```python
R = [5, 6]
D = [4]
```

**Turn 3:** Dire acts because `4 < 5`. It bans Radiant at index `5` and returns at index `4 + 5 = 9`.

```python
R = [6]
D = [9]
```

**Turn 4:** Radiant acts because `6 < 9`. It bans the remaining Dire senator.

```python
R = [11]
D = []
```

Dire has no senators remaining, so Radiant wins.

**Output:**

```python
"Radiant"
```

## 28.3.5 Complexity

**Time Complexity: O(n)**

We visit every senator once to place their index into the appropriate queue. During the simulation, each senator is removed at most once, and queue operations such as `append()` and `popleft()` take O(1) time. Therefore, the total time grows linearly with the number of senators, giving O(n).

**Space Complexity: O(n)**

We use two queues to store the indices of the senators. In the worst case, all `n` senators are stored across these queues. Therefore, the extra space required grows linearly with the input size, giving O(n).

## 28.3.6 Edge Cases

- **Only Radiant:** `"RRR"` → `"Radiant"`
- **Only Dire:** `"DDD"` → `"Dire"`
- **Radiant acts first:** `"RD"` → `"Radiant"`
- **Dire acts first:** `"DR"` → `"Dire"`
- **Unequal party sizes:** `"RRDDD"` → `"Radiant"`

## 28.3.7 Attempts and Mistakes

In my first attempt, I correctly created two queues and tried to store the senators' indices using `enumerate()`. However, I made a few mistakes:

1. **Incorrect syntax:** I forgot `in` in the loop. The correct syntax is `for i, sen in enumerate(senate):`.
2. **Missing parentheses:** I wrote `popleft` instead of `popleft()`, so the method was not executed.
3. **Incorrect updated index:** I initially appended only `len(senate)`. Instead, I needed to add the original string length to the senator's current index, such as `r + len(senate)`.

I learned how two queues can simulate turns in a game and how updating indices preserves the correct order across rounds.
