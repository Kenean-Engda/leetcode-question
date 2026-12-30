## 25.3.1 Problem in My Own Words

I am given a list of asteroids represented by integers.

- A positive number means the asteroid is moving to the right.
- A negative number means the asteroid is moving to the left.
- The absolute value represents its size.

When two asteroids collide, the smaller one explodes. If both have the same size, both explode.

My task is to return the asteroids that remain after all possible collisions.

## 25.3.2 Key Idea / Pattern

The main idea is to use a **Stack** to keep track of asteroids that have not been destroyed.

A collision can only happen when:
- The asteroid at the top of the stack is positive (moving right).
- The current asteroid is negative (moving left).

This means they are moving toward each other.

I use a `while` loop because one asteroid can destroy multiple asteroids before it either gets destroyed or survives.

## 25.3.3 Step-by-Step Approach

1. Create an empty stack called `state`.
2. Loop through every asteroid in the input list.
3. Check whether a collision is possible:
   - The stack is not empty.
   - The current asteroid is negative.
   - The top asteroid in the stack is positive.
4. If the previous asteroid is smaller than the current asteroid:
   - Remove the previous asteroid using `pop()`.
   - Use `continue` to check whether the current asteroid can collide with another asteroid.
5. If both asteroids have equal sizes:
   - Remove the previous asteroid.
   - Use `break` because the current asteroid also gets destroyed.
6. If the previous asteroid is larger:
   - Use `break` because the current asteroid gets destroyed.
7. Use the `while...else` structure to append the current asteroid if it survives.
8. Return the remaining asteroids.

## 25.3.4 Walkthrough on an Example

**Input:**
```python
asteroids = [10, 2, -5]
```

**Step 1:** Process `10`.

The stack is empty, so append `10`.

```python
state = [10]
```

**Step 2:** Process `2`.

Both `10` and `2` are moving right, so no collision occurs.

```python
state = [10, 2]
```

**Step 3:** Process `-5`.

The current asteroid is moving left, and the top asteroid `2` is moving right.

A collision occurs.

- `2` is smaller than `5`.
- Remove `2` from the stack.
- Continue checking because `-5` might collide with another asteroid.

Now the stack is:

```python
state = [10]
```

Compare `10` with `-5`.

- `10` is larger than `5`.
- Therefore, `-5` gets destroyed.

Final result:

```python
[10]
```

## 25.3.5 Complexity

**Time Complexity: O(n)**

Each asteroid is added to the stack at most once and removed at most once. Therefore, even though we use a `while` loop inside a `for` loop, the overall time complexity is O(n).

**Space Complexity: O(n)**

In the worst case, all asteroids survive and are stored in the stack.

## 25.3.6 Edge Cases

- **No collisions:** `[5, 10]` → `[5, 10]`
- **Equal-sized collision:** `[8, -8]` → `[]`
- **Smaller asteroid destroyed:** `[5, -3]` → `[5]`
- **Larger asteroid destroys multiple asteroids:** `[10, 2, -5]` → `[10]`
- **All asteroids move in the same direction:** `[-2, -1, 3, 4]` → `[-2, -1, 3, 4]`

## 25.3.7 Attempts and Mistakes

In my first attempt, I correctly identified the collision condition and used a stack with a `while` loop.

However, I made two mistakes:

1. **Appending an asteroid when it should be destroyed**

   In my original `else` block, I used `state.append(num)`. But when the asteroid on top of the stack is larger, the current negative asteroid gets destroyed. Therefore, I needed to use `break`.

2. **Not handling asteroids that do not collide**

   I initially did not append asteroids that never entered the `while` loop. For example, when processing `[5, 10]`, both asteroids should remain in the stack.

I corrected these mistakes by using Python's `while...else` structure.

The `else` block executes when the `while` loop finishes normally without encountering `break`. This allows me to append the current asteroid only when it survives.
