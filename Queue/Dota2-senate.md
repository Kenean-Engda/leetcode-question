## 28.3.1 Problem in My Own Words

I am given a string containing two types of senators: `R`, representing the Radiant party, and `D`, representing the Dire party. Each senator gets a turn in the order they appear in the original string. When a senator gets their turn, they can ban one senator from the opposing party, preventing that senator from participating in any future rounds.

The process continues until all senators from one party have been banned. My task is to determine which party wins and return either `"Radiant"` or `"Dire"`.

## 28.3.2 Key Idea / Pattern

The main idea is to use two separate queues, one for Radiant senators and another for Dire senators. Instead of storing the letters themselves, I store their original indices (positions) in the string. This allows me to determine which senator gets to act first because the senator with the smaller index always has the earlier turn.

I use the FIFO principle of a queue to process senators in their correct order. When a senator survives a round, I give them another turn by adding the length of the original string to their current index. This represents their next turn in the following round while maintaining the correct order.

## 28.3.3 Step-by-Step Approach

First, I create two empty queues using `deque`, one called `R` for Radiant and another called `D` for Dire. I then loop through the original string using `enumerate()` to get both the index and the character of each senator. If the character is `"R"`, I append its index to the Radiant queue; otherwise, I append it to the Dire queue.

After filling both queues, I use a `while` loop that continues as long as both queues contain senators. Inside the loop, I compare the first indices of both queues. If the first Radiant index is smaller, Radiant gets to act first. I remove the acting Radiant senator and the first Dire senator because that Dire senator has been banned. Then I append the surviving Radiant senator's updated index, calculated by adding the original string length.

If the first Dire index is smaller, the same process happens in reverse. I remove the acting Dire senator and the first Radiant senator, then append the updated index of the surviving Dire senator. This process continues until one of the queues becomes empty.

Finally, I check which queue still contains senators. If `R` is not empty, I return `"Radiant"`. Otherwise, I return `"Dire"`.

## 28.3.4 Walkthrough on an Example

**Input:**

```python
senate = "RRDDD"
```

The original indices are:

```python
# Index:   0  1  2  3  4
# Senate:  R  R  D  D  D
```

The initial queues are:

```python
R = [0, 1]
D = [2, 3, 4]
```

The original string has a length of `5`, which means I add `5` to the index of every surviving senator when giving them another turn.

**Turn 1:** I compare the first indices: Radiant has `0`, while Dire has `2`. Since `0 < 2`, Radiant acts first and bans the Dire senator at index `2`. Radiant survives and gets another turn at index `0 + 5 = 5`.

```python
R = [1, 5]
D = [3, 4]
```

**Turn 2:** I compare the first indices again: Radiant has `1`, while Dire has `3`. Since `1 < 3`, Radiant acts first again and bans the Dire senator at index `3`. The surviving Radiant senator gets another turn at index `1 + 5 = 6`.

```python
R = [5, 6]
D = [4]
```

**Turn 3:** Now Radiant has index `5`, while Dire has index `4`. Since `4 < 5`, Dire acts first and bans the Radiant senator at index `5`. Dire survives and gets another turn at index `4 + 5 = 9`.

```python
R = [6]
D = [9]
```

**Turn 4:** Radiant has index `6`, while Dire has index `9`. Since `6 < 9`, Radiant acts first and bans the remaining Dire senator.

```python
R = [11]
D = []
```

The Dire queue is now empty, meaning no Dire senators remain. Therefore, Radiant wins.

**Output:**

```python
"Radiant"
```

## 28.3.5 Complexity

**Time Complexity: O(n)**

I process each senator using the two queues. Every senator is removed from their queue at most once because each senator can only be banned once. Therefore, the total number of queue operations is proportional to the original string length, making the time complexity O(n).

**Space Complexity: O(n)**

I use two queues to store the indices of the Radiant and Dire senators. In the worst case, all senators are stored in these queues, so the additional space required is O(n).

## 28.3.6 Edge Cases

If the string contains only Radiant senators, such as `"RRR"`, the Dire queue remains empty from the beginning, so Radiant wins immediately. The same applies if the string contains only Dire senators, such as `"DDD"`, where Dire wins.

Another important case is when both parties have only one senator, such as `"RD"`. Radiant acts first because its index is smaller, bans Dire, and wins. If the order is `"DR"`, Dire acts first and wins instead.

The solution also handles situations where one party has more senators than the other, because the queues automatically remove banned senators and continue processing the surviving ones in the correct order.

## 28.3.7 Attempts and Mistakes

In my first attempt, I correctly created two queues and used `enumerate()` to store the indices of the Radiant and Dire senators. However, I initially forgot the `in` keyword in my `enumerate()` loop and needed to correct the syntax.

I also initially used `popleft` without parentheses. Since `popleft` is a method, I needed to call it using `popleft()` to actually remove an element from the queue.

Another important mistake was appending only `len(senate)` to the queue. This would give every surviving senator the same updated index. I corrected this by first saving the senator's current index using `popleft()` and then appending that saved index plus the original string length.

Through this problem, I learned how two queues can work together to simulate turns in a game. I also understood how adding the original string length allows a surviving senator to participate in the next round without losing the correct order of turns.
