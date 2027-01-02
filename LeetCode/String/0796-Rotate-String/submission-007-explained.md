# 796. Rotate String

- Platform: LeetCode
- Difficulty: Easy
- Topics: String, String Matching
- Language: python
- Result: 2 ms, 12.2 MB
- Problem: https://leetcode.com/problems/rotate-string/
- Code: [submission-007.py](submission-007.py)

---

## Quick summary
> **Pattern:** String Doubling (Concatenation + Substring Search)
> **Core idea:** Joining `s` to itself creates a double string that holds every possible shift of `s`. If `goal` has the same length as `s` and appears inside that double string, it is a valid shift.
> **Complexity:** Time `O(n)` | Space `O(n)`
> **Memory trick:** Double the string, then search inside!

## 1. The problem in simple words
You get two strings, `s` and `goal`. A shift moves the first letter of `s` to the very end. Return `True` if `s` can become `goal` after any number of shifts, and `False` otherwise.

Think of a circular **bus route** with stops `A -> B -> C`. No matter which stop the bus starts at (`A-B-C`, `B-C-A`, or `C-A-B`), the circular order of stops stays the same.

* **Example:** Input `s = "abc"`, `goal = "cab"` -> Output: `True`.
* **Why:** Shifting `"a"` then `"b"` from the front to the back turns `"abc"` into `"cab"`.

## 2. The idea
**Slow way:** Shift `s` one letter at a time and check after each shift if it matches `goal`.

**Your approach:** Write the **bus route** twice in a row: `"abc"` + `"abc"` becomes `"abcabc"`. Notice how every valid shift (`"abc"`, `"bca"`, `"cab"`) sits right inside `"abcabc"`. So you just check two things: do `s` and `goal` have the same length, and is `goal` inside `"abcabc"`?

**How to spot this:** Whenever a problem asks about circular shifts or rotations of a sequence, try doubling the original sequence.

## 3. Your code, explained

```python
temp=s+s
```
The `+` operator joins two strings end-to-end. This creates the doubled **bus route** (for `s = "abc"`, `temp` becomes `"abcabc"`).
*If removed:* You only have one copy of `s`, so shifted routes like `"cab"` get cut across the ends and will not be found.

```python
if len(s)==len(goal):
```
The `len()` function counts how many characters are in a string. A shifted bus route must have the exact same number of stops as the original route.
*If removed:* A shorter string like `goal = "ab"` would be found inside `"abcabc"` and wrongly return `True`.

```python
    if goal in temp:
        return True
    else:
        return False
```
The `in` keyword checks if the left string appears anywhere inside the right string. Here it checks if `"cab"` appears inside `"abcabc"`. If yes, your code returns `True`; otherwise it returns `False`.

```python
return False
```
If the lengths do not match, your code skips the `in` check and runs this line to return `False`.

## 4. Dry run
Trace with `s = "abc"`, `goal = "cab"`:

| Step | Code line | `temp` | `len(s)==len(goal)` | `goal in temp` | Returned |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `temp=s+s` | `"abcabc"` | - | - | - |
| 2 | `if len(s)==len(goal):` | `"abcabc"` | `True` (`3==3`) | - | - |
| 3 | `if goal in temp:` | `"abcabc"` | `True` | `True` | - |
| 4 | `return True` | `"abcabc"` | `True` | `True` | `True` |

**Edge case:** If `s = "abc"` and `goal = "abcd"`, the lengths are `3` and `4` (not equal), so the code skips the `in` check and returns `False`.

## 5. Complexity
Here, `n` is the number of characters in `s`.

* **Time complexity:** `O(n)` because building `s + s` and searching with `in` both scan through the characters in linear time. For example, 10 characters takes about 10 steps, and 1,000 characters takes about 1,000 steps.
* **Space complexity:** `O(n)` because `temp` stores a new string of size `2n`. For example, 10 characters needs space for 20 characters, and 1,000 characters needs space for 2,000.

## 6. Revision
- **Pattern:** String Doubling (Concatenation + Substring Search)
- **Common mistakes:**
  - Forgetting to check `len(s) == len(goal)` before searching inside `s + s`.
  - Doing `temp = s + s` when `s` and `goal` have different lengths without guarding it.
- **Quick quiz:**
  - *Q1:* What does your code return if `s = "aa"` and `goal = "a"`?
    *A1:* `False`, because `len(s) == len(goal)` is `False` (`2 != 1`).
  - *Q2:* Why does `"cab"` appear inside `"abcabc"`?
    *A2:* Doubling `"abc"` connects the end (`"c"`) directly to the start (`"ab"`).
- **Practice next:** **LeetCode 459. Repeated Substring Pattern** — it uses the exact same `s + s` doubling trick to check repeating patterns in a string.
