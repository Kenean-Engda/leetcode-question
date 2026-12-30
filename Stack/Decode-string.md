## 26.3.1 Problem in My Own Words

I am given an encoded string containing numbers, letters, and square brackets.

The number before a pair of brackets tells me how many times I need to repeat the string inside those brackets.

My task is to decode the entire string and return the final result.

For example:

```python
s = "3[a2[c]]"
```

The inner part `2[c]` becomes `cc`, so the expression becomes `3[acc]`.

The final result is:

```python
"accaccacc"
```

## 26.3.2 Key Idea / Pattern

The main idea is to use a **Stack** to handle nested brackets.

I use three variables:

- `stack`: Stores previous strings and their repetition numbers.
- `current_num`: Stores the number of times the current string must be repeated.
- `current_string`: Stores the string I am currently building.

Whenever I encounter an opening bracket `[`, I save the current string and repetition number in the stack.

Whenever I encounter a closing bracket `]`, I retrieve the saved values and combine them with the decoded string.

This works because a stack follows the LIFO principle (Last In, First Out), which is useful for decoding nested expressions from the inside out.

## 26.3.3 Step-by-Step Approach

1. Create an empty stack.
2. Initialize `current_num` to `0` and `current_string` to an empty string.
3. Loop through every character in the encoded string.
4. If the character is a digit:
   - Convert it into an integer.
   - Update `current_num` using `current_num * 10 + int(char)`.
   - This also handles numbers with multiple digits.
5. If the character is an opening bracket `[`:
   - Push a tuple containing `current_string` and `current_num` into the stack.
   - Reset both variables.
6. If the character is a closing bracket `]`:
   - Pop the previous string and repetition number from the stack.
   - Repeat the current string using `current_string * repeat`.
   - Combine it with the previous string.
7. Otherwise, the character is a letter, so append it to `current_string`.
8. Return the final decoded string.

## 26.3.4 Walkthrough on an Example

**Input:**

```python
s = "3[a2[c]]"
```

**Step 1:** Read `3`.

```python
current_num = 3
```

**Step 2:** Read `[`.

Save the current string and repetition number:

```python
stack = [("", 3)]
```

Reset the variables:

```python
current_string = ""
current_num = 0
```

**Step 3:** Read `a`.

```python
current_string = "a"
```

**Step 4:** Read `2`.

```python
current_num = 2
```

**Step 5:** Read `[`.

Save the current state:

```python
stack = [
    ("", 3),
    ("a", 2)
]
```

Reset the variables again.

**Step 6:** Read `c`.

```python
current_string = "c"
```

**Step 7:** Read `]`.

Pop the most recent values:

```python
previous_string = "a"
repeat = 2
```

Decode the inner expression:

```python
current_string = "a" + "c" * 2
```

Result:

```python
current_string = "acc"
```

**Step 8:** Read the final `]`.

Pop the remaining values:

```python
previous_string = ""
repeat = 3
```

Decode the outer expression:

```python
current_string = "" + "acc" * 3
```

Final result:

```python
"accaccacc"
```

## 26.3.5 Complexity

**Time Complexity: O(n + m)**

- `n` represents the length of the encoded input.
- `m` represents the length of the decoded output.

I process every input character once, and constructing the decoded output takes time proportional to its final length.

**Space Complexity: O(n + m)**

The stack can store information proportional to the input length, while the decoded string requires space proportional to its output length.

## 26.3.6 Edge Cases

- **Single character:** `"a"` → `"a"`
- **Simple repetition:** `"3[a]"` → `"aaa"`
- **Nested brackets:** `"3[a2[c]]"` → `"accaccacc"`
- **Multiple encoded sections:** `"2[abc]3[cd]ef"` → `"abcabccdcdcdef"`
- **Multiple-digit repetition:** `"10[a]"` → `"aaaaaaaaaa"`
- **Letters outside brackets:** `"2[abc]ef"` → `"abcabcef"`

## 26.3.7 Attempts and Mistakes

I used a stack-based approach to solve this problem.

One important concept I learned is how to store multiple values together using a tuple:

```python
stack.append((current_string, current_num))
```

This allows me to save both the previous string and its repetition number.

I also learned how to build a multi-digit number using:

```python
current_num = current_num * 10 + int(char)
```

For example, when reading `2` followed by `3`, the result becomes `23`, not just `3`.

Another important lesson is that nested brackets must be decoded from the inside out. The stack makes this possible because it always retrieves the most recently saved information first.
