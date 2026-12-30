## 27.3.1 Problem in My Own Words

I need to create a class called `RecentCounter` that counts how many requests happened recently.

Every time the `ping(t)` method is called, it receives a timestamp `t`.

I need to count the requests that happened within the time interval:

\[
[t-3000,\ t]
\]

Both endpoints are included.

For example:

```python
counter = RecentCounter()

counter.ping(1)     # 1
counter.ping(100)   # 2
counter.ping(3001)  # 3
counter.ping(3002)  # 3
```

## 27.3.2 Key Idea / Pattern

The main idea is to use a **Queue** to store timestamps.

A Queue follows the FIFO principle (First In, First Out).

Since timestamps arrive in increasing order, the oldest timestamp is always at the front of the queue.

I use `deque` from Python's `collections` module because it allows efficient insertion at the back and removal from the front.

I only keep timestamps that belong to the current valid time interval.

## 27.3.3 Step-by-Step Approach

1. Import `deque` from the `collections` module.
2. Create a class called `RecentCounter`.
3. Inside `__init__`, initialize an empty queue using `self.queue = deque()`.
4. Inside `ping(t)`, append the new timestamp to the queue using `self.queue.append(t)`.
5. Calculate the beginning of the valid time interval using `t - 3000`.
6. Use a `while` loop to check whether the oldest timestamp is smaller than `t - 3000`.
7. If it is smaller, remove it using `self.queue.popleft()`.
8. Repeat until every remaining timestamp belongs to the valid interval.
9. Return the number of timestamps remaining using `len(self.queue)`.

## 27.3.4 Walkthrough on an Example

**Input:**

```python
counter = RecentCounter()

counter.ping(1)
counter.ping(100)
counter.ping(3001)
counter.ping(3002)
```

**Step 1:** Call `ping(1)`.

The queue is initially empty.

Append `1`:

```python
queue = [1]
```

Valid range: `[−2999, 1]`

Result: `1`

**Step 2:** Call `ping(100)`.

Append `100`:

```python
queue = [1, 100]
```

Valid range: `[-2900, 100]`

Both timestamps are valid.

Result: `2`

**Step 3:** Call `ping(3001)`.

Append `3001`:

```python
queue = [1, 100, 3001]
```

Valid range: `[1, 3001]`

All three timestamps are valid.

Result: `3`

**Step 4:** Call `ping(3002)`.

Append `3002`:

```python
queue = [1, 100, 3001, 3002]
```

Valid range: `[2, 3002]`

The timestamp `1` is smaller than `2`, so remove it.

```python
queue = [100, 3001, 3002]
```

All remaining timestamps are valid.

Result: `3`

## 27.3.5 Complexity

**Time Complexity: O(1) amortized per ping**

Each timestamp is added once and removed at most once. Although the `while` loop may remove multiple timestamps during one call, the total work across all calls is linear.

**Space Complexity: O(n)**

In the worst case, the queue stores all timestamps if none become outdated.

## 27.3.6 Edge Cases

- **First request:** `ping(1)` → `1`
- **Multiple requests within the interval:** `ping(100)` after `ping(1)` → `2`
- **Timestamp exactly at the lower boundary:** `ping(3001)` after `ping(1)` → `3`, because the lower endpoint is included.
- **Timestamp outside the interval:** `ping(3002)` removes timestamp `1` because it is outside `[2, 3002]`.
- **Only one recent request remains:** The method returns `1`.

## 27.3.7 Attempts and Mistakes

My first attempt was:

```python
class RecentCounter:

    def __init__(self):
        queue = deque()
```

I made one mistake: I used `queue` instead of `self.queue`.

The variable `queue` was local to the constructor, so the `ping()` method could not access it.

I corrected it by using:

```python
self.queue = deque()
```

My next attempt correctly added timestamps and removed outdated ones:

```python
self.queue.append(t)

while self.queue[0] < t - 3000:
    self.queue.popleft()
```

However, I initially returned the queue itself:

```python
return self.queue
```

The problem requires the number of requests, not the queue. I corrected this using:

```python
return len(self.queue)
```
