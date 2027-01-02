# 796. Rotate String

- Difficulty: Easy
- Topics: String, String Matching
- Language: python
- Runtime: 0 ms | Memory: 12.3 MB
- Problem: https://leetcode.com/problems/rotate-string/
- Code: [submission-005.py](submission-005.py)

---

## 1. Understand the problem

*(Note: Since only the problem title and your code were provided, I am assuming the standard LeetCode 796 problem statement: you are given two strings, `s` and `goal`, and you need to check if `s` can become `goal` after moving the first character of `s` to the very end, zero or more times.)*

### What the problem asks
We are given two pieces of text (called **strings** in Python):
- **Input 1 (`s`)**: The starting word or text.
- **Input 2 (`goal`)**: The target word or text we want to see if we can reach.
- **Output**: Either `True` (yes, it is possible) or `False` (no, it is not possible).

What we must find is whether `goal` is just a **rotated version** of `s`. A single rotation (or "shift") means taking the leftmost letter of `s` and moving it to the rightmost end. You are allowed to do this as many times as you want—even zero times (if `s` and `goal` are already identical).

### Real-world analogy
Imagine beads strung onto a circular bracelet with the letters `'a'`, `'b'`, `'c'`, `'d'`, `'e'` in a loop. Even if you spin the bracelet in your hand so a different bead is at the top, the order of the beads around the circle stays the same. 

Now imagine cutting the bracelet open to lay it flat in a line. Depending on where you cut it, `'abcde'` could lay flat as `'bcdea'` or `'cdeab'`. The problem is asking: *"If `s` and `goal` are laid out flat, could they have come from the exact same circular bracelet?"*

### A small example
Suppose:
- `s = "abcde"`
- `goal = "cdeab"`

Let's shift `s` one letter at a time from the front to the back:
1. Start: `"abcde"`
2. Shift 1 (move `'a'` to the end): `"bcdea"`
3. Shift 2 (move `'b'` to the end): `"cdeab"` -> **This matches `goal`!**

Since we matched `goal`, the output should be `True`.

On the other hand, if `s = "abcde"` and `goal = "abced"`, no matter how many times you move the front letter to the back, `'e'` and `'d'` are in the wrong order, so the output should be `False`.

---

## 2. Understand the approach

### The brute-force (step-by-step) idea and why it can be slow
The most direct way to solve this would be to actually simulate every possible rotation one by one:
1. Move the first letter of `s` to the end to make a new string.
2. Check if it equals `goal`.
3. Repeat this for every possible position (up to the length of `s`).

While this works, creating a brand-new rotated string and comparing it to `goal` at every single step does a lot of repetitive work, especially if the strings are very long.

### Your code's approach and why it works
Your code uses a super clever trick! Instead of rotating `s` over and over again, you join `s` to itself: `temp = s + s`.

Why does gluing `s` to itself work? Let's look at `s = "abcde"` glued to itself:
`temp = "abcdeabcde"`

Now look closely inside `"abcdeabcde"`. Every single possible rotation of `"abcde"` is hiding right there as a continuous slice!
- `"abcde"` -> **`abcde`**`abcde` (0 shifts)
- `"bcdea"` -> `a`**`bcdea`**`bcde` (1 shift)
- `"cdeab"` -> `ab`**`cdeab`**`cde` (2 shifts)
- `"deabc"` -> `abc`**`deabc`**`de` (3 shifts)
- `"eabcd"` -> `abcd`**`eabcd`**`e` (4 shifts)

Because `s + s` wraps the end of the first copy straight back into the beginning of the second copy, **every possible circular rotation appears as an unbroken piece inside `temp`**.

There is just **one catch** your code smartly handles: what if `s = "abcde"` and `goal = "cde"`? `"cde"` appears inside `"abcdeabcde"`, even though `"cde"` is shorter than `s` and can never be a valid rotation! Checking that `s` and `goal` have the **exact same length** first prevents this false alarm.

### How to recognise this pattern in future questions
Whenever a problem mentions **rotations**, **circular arrays**, **wrap-around**, or **cyclic shifts**, immediately think: *"What happens if I glue the string or list to itself (`s + s`)?"* Doubling the input turns a tricky wrap-around problem into a simple "is this piece inside that longer piece?" search problem.

---

## 3. Your code, line by line

Let's walk through every single line of your exact code so you understand both *what* it does and *why* it is written that way.

```python
class Solution(object):
```
- **What it does:** This creates a container (called a **class**) named `Solution` that LeetCode uses to organize and run your answer.
- **Syntax for beginners:** A `class` is like a blueprint or folder that holds related code. You don't need to write this from scratch on LeetCode—the platform provides it for you.
- **What happens if removed/changed:** LeetCode expects to find a `Solution` class to test your code, so removing or renaming it would cause a test error.

```python
    def rotateString(self, s, goal):
```
- **What it does:** This defines a **function** (a reusable block of instructions) named `rotateString`. When it is inside a class, we call it a **method**. It receives two inputs from the problem: `s` and `goal`.
- **Syntax for beginners:**
  - `def` is short for "define"—it tells Python you are creating a function.
  - `self` is a special first input required for functions inside a class; it refers to the `Solution` object itself.
  - Indentation (the spaces at the start of the line) tells Python that this function belongs *inside* `class Solution`.
- **What happens if removed/changed:** LeetCode specifically calls `rotateString` with `s` and `goal`. Changing its name or parameters breaks the connection to LeetCode's tests.

```python
        temp=s+s
```
- **What it does:** This glues the string `s` to another copy of `s` and saves the combined result in a **variable** (a named storage box) called `temp`. For example, if `s` is `"abc"`, `temp` becomes `"abcabc"`.
- **Why it is needed:** This creates the doubled string that holds every possible rotation of `s`.
- **Syntax for beginners:**
  - The `+` sign between two strings does **concatenation** (gluing text together end-to-end), not math addition.
  - The single `=` sign does **assignment**. It means *"take the value on the right (`s + s`) and store it inside the name on the left (`temp`)."*
- **What happens if removed/changed:** If you remove this line, `temp` won't exist and Python will crash when you try to use `temp` later. If you only wrote `temp = s`, rotations that wrap around from the end back to the start wouldn't be found.

```python
        if len(s)==len(goal):
```
- **What it does:** This checks whether the number of characters in `s` is equal to the number of characters in `goal`. Only if they are equal does Python run the indented code underneath.
- **Why it is needed:** A rotation only rearranges existing characters; it never adds or deletes characters. If `s` and `goal` have different lengths, `goal` can *never* be a rotation of `s`. Without this check, a shorter string like `"ab"` would falsely be found inside `"abcabc"`.
- **Syntax for beginners:**
  - `if` asks a yes/no question. If the answer is yes (`True`), Python enters the indented block below it.
  - `len(...)` is a built-in Python function that counts how many characters are in a string (for example, `len("abc")` is `3`).
  - `==` (double equals) **compares** two values to ask *"are these equal?"* Notice the difference: single `=` *stores* a value, while double `==` *checks* equality.
  - The colon `:` at the end marks the start of the indented block of code that belongs to this `if`.
- **What happens if removed/changed:** If you remove this check, inputs like `s = "abcde"` and `goal = "cde"` would wrongly return `True` instead of `False`.

```python
            if goal in temp:
```
- **What it does:** Since we are now sure `s` and `goal` have the same length, this line asks: *"Does the entire text of `goal` appear anywhere inside `temp`?"*
- **Why it is needed:** This is the core check! Because `temp` holds every rotation of `s`, finding `goal` inside `temp` proves that `goal` is a valid rotation of `s`.
- **Syntax for beginners:**
  - The `in` keyword checks if the string on the left (`goal`) is a **substring** (an unbroken piece) inside the string on the right (`temp`).
  - Notice this `if` is indented *further* than `if len(s) == len(goal):`. That means it is a **nested `if`**—it only runs when the outer `if` is true.
- **What happens if removed/changed:** Without this line, we wouldn't actually check if the letters match in rotated order—we'd only know the lengths match.

```python
                return True
```
- **What it does:** If `goal` was found inside `temp`, this immediately ends the function and sends back the answer `True`.
- **Why it is needed:** We found a valid rotation, so our job is done and we report success.
- **Syntax for beginners:**
  - `return` exits the function right away and hands back whatever value is next to it.
  - `True` (with a capital `T`) is a **boolean** value representing "yes / true".
- **What happens if removed/changed:** If removed or changed to `False`, the function would never give `True` even when `goal` is a valid rotation.

```python
            else:
                return False
```
- **What it does:** If `goal in temp` was *not* true (meaning `s` and `goal` are the same length, yet `goal` is nowhere inside `temp`), Python jumps to `else:` and sends back `False`.
- **Why it is needed:** It handles the case where lengths match, like `s = "abcde"` and `goal = "abced"`, but the rotation doesn't match.
- **Syntax for beginners:**
  - `else:` is paired with the `if` directly above it at the same indentation level. It means *"otherwise, if the `if` condition was false, do this instead."*
  - `False` (with a capital `F`) is the boolean value representing "no / false".
- **What happens if removed/changed:** Interestingly, if you removed these two lines, Python would still drop down to the final `return False` at the bottom of your function! Having `else: return False` just makes your intention very clear and explicit when reading it.

```python
        return False
```
- **What it does:** Notice the indentation here—this line lines up with `if len(s) == len(goal):`, NOT inside it. So if `len(s) == len(goal)` was false (their lengths didn't match), Python skips the whole `if` block and reaches this line, returning `False`.
- **Why it is needed:** If `s` and `goal` have different lengths, the function *must* still return a boolean answer (`False`).
- **What happens if removed/changed:** If you removed this line and `s` and `goal` had different lengths, Python would reach the end of the function with no `return` statement and return `None` (nothing) instead of `False`, which would fail the LeetCode test!

---

## 4. Dry run

Let's trace your exact code step by step on a small example:
- `s = "abc"`
- `goal = "cab"`

| Step | Line of code | What happens / Check | `s` | `goal` | `temp` | Returned |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `def rotateString(self, s, goal):` | Function starts with inputs | `"abc"` | `"cab"` | *(not created yet)* | — |
| 2 | `temp=s+s` | Joins `"abc" + "abc"` | `"abc"` | `"cab"` | `"abcabc"` | — |
| 3 | `if len(s)==len(goal):` | Checks `len("abc") == len("cab")` -> `3 == 3` (`True`), enters block | `"abc"` | `"cab"` | `"abcabc"` | — |
| 4 | `if goal in temp:` | Checks `"cab" in "abcabc"` -> found at `"ab` **`cab`** `c"` (`True`), enters block | `"abc"` | `"cab"` | `"abcabc"` | — |
| 5 | `return True` | Exits function and returns `True` | `"abc"` | `"cab"` | `"abcabc"` | `True` |

### Explaining every variable change in words
1. **At the start (Step 1):** `s` holds `"abc"` and `goal` holds `"cab"`. Neither changes during the entire function.
2. **At Step 2:** `temp` is created for the first time. Python takes `s` (`"abc"`), glues another copy of `s` (`"abc"`) onto the end, and stores `"abcabc"` in `temp`.
3. **At Step 3:** No variables change. Python calculates the length of `s` (`3`) and the length of `goal` (`3`). Since `3 == 3` is true, Python steps inside the outer `if` block.
4. **At Step 4:** No variables change. Python scans `temp` (`"abcabc"`) to see if `"cab"` appears inside it consecutively. It finds `"cab"` starting at the 3rd character (`ab` + `cab` + `c`). Since the answer is yes, Python steps inside the inner `if` block.
5. **At Step 5:** Python hits `return True`, immediately stops running the function, and outputs `True`. (The `else: return False` and the final `return False` are never reached.)

*(Bonus check: What if `goal` was `"ca"`? At Step 3, `len("abc")` is `3` and `len("ca")` is `2`. Since `3 == 2` is false, Python skips Steps 4 and 5 completely and jumps straight to the last line `return False`.)*

---

## 5. Complexity

Here, let **$n$** represent the **length of the string `s`** (how many characters are in `s`).

### Time Complexity
- **Creating `temp = s + s`:** Python has to copy every character of `s` twice to build the new string of length $2n$. That takes about $2n$ steps, which grows linearly with $n$, written as **$O(n)$**.
- **Checking `len(s) == len(goal)`:** Python keeps track of string lengths automatically, so checking `len()` is instant—**$O(1)$** (constant time).
- **Checking `goal in temp`:** Python searches for `goal` (length $n$) inside `temp` (length $2n$).
  - In the **typical/average case** (and using fast substring search inside Python), this takes roughly **$O(n)$** operations.
  - In the **worst theoretical case** (for tricky repeating patterns where a basic search checks every starting spot and compares up to $n$ characters each time), substring matching can take up to $n \times n = n^2$ operations, written as **$O(n^2)$**.
- **Overall Time Complexity:** **$O(n)$** on average / in practice (and **$O(n^2)$** worst case depending on the underlying substring search). That's why your submission ran in **0 ms**—for typical LeetCode string sizes, it is super fast!

### Space Complexity
- **Extra memory used:** You created a new string `temp` of length $2n$.
- Because the extra memory grows directly in proportion to the length $n$ of the input string `s`, the space complexity is **$O(n)$**. (If `s` gets 10 times longer, `temp` also needs 10 times more memory.)

---

## 6. Revision

### Short summary
To check if `s` can rotate into `goal`, double `s` into `temp = s + s`. Make sure `s` and `goal` have the exact same length, and then check if `goal` appears inside `temp`.

### Pattern name
**String Concatenation for Rotation / Cyclic Shift (`s + s` trick)**

### Common mistakes to watch out for
1. **Forgetting the length check (`len(s) == len(goal)`):** Without it, a shorter string like `"ab"` will be found inside `"abcabc"` and wrongly return `True`.
2. **Writing `=` instead of `==` inside `if`:** `if len(s) = len(goal):` causes a syntax error because `=` is for storing values, while `==` is for comparing them.
3. **Forgetting the final `return False`:** If the lengths don't match and there is no `return False` outside the `if`, Python returns `None` instead of `False`.
4. **Checking `s in temp` instead of `goal in temp`:** `s` is always inside `s + s`, so that would always be `True`!

### Important Python syntax used
- **`+` on strings:** Joins two strings end-to-end (`"hi" + "hi"` $\rightarrow$ `"hihi"`).
- **`len(x)`:** Counts the number of characters in string `x`.
- **`==`:** Checks if two values are equal (`True` or `False`).
- **`a in b`:** Checks if string `a` appears as an unbroken piece inside string `b`.
- **`if` / `else` and indentation:** Controls which lines of code run based on true/false conditions.

### Three revision questions (with answers)

1. **Question:** Why do we need `if len(s) == len(goal):` if `goal in temp` already checks if `goal` is inside `s + s`?
   **Answer:** Because if `goal` is *shorter* than `s` (for example, `s = "abcde"` and `goal = "cde"`), `goal` can appear inside `s + s` even though it is not a valid rotation of `s`. A rotation must always have the exact same length as the original string.

2. **Question:** What happens in your code if `s` and `goal` are both empty strings (`""` and `""`)?
   **Answer:** `temp` becomes `"" + ""` which is `""`. Then `len("") == len("")` is `0 == 0` (`True`). Next, `"" in ""` is `True`, so the function returns `True`—which is correct because rotating an empty string 0 times gives an empty string!

3. **Question:** Why does `s + s` contain *every* possible rotation of `s`?
   **Answer:** Because gluing `s` onto the end of itself connects the last character of `s` directly to the first character of `s`. That removes the "edge" at the end of the string and turns it into a seamless wrap-around, so every cut of length `len(s)` inside `s + s` represents one rotation.

### One similar practice problem
- **LeetCode 28. Find the Index of the First Occurrence in a String** (Easy) — great for practicing how `in` / substring matching works in Python.
- *(Once you're comfortable with loops and indexing)* **LeetCode 189. Rotate Array** (Medium) — applies the rotation idea to lists of numbers instead of strings.

### Memory trick
> **"Same size? Double `s` and peek inside!"**
> 1. **Same size?** (`len(s) == len(goal)`)
> 2. **Double `s`** (`temp = s + s`)
> 3. **Peek inside!** (`goal in temp`)
