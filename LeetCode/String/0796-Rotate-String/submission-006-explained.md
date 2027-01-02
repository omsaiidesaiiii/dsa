# 796. Rotate String

- Difficulty: Easy
- Topics: String, String Matching
- Language: python
- Runtime: 1 ms | Memory: 12.5 MB
- Problem: https://leetcode.com/problems/rotate-string/
- Code: [submission-006.py](submission-006.py)

---

## Quick summary
- **Pattern:** String Doubling (Concatenation)
- **Core idea:** Join `s` with itself (`s + s`) so every possible shift appears inside it. Then check if `s` and `goal` have the same length and `goal` is inside that doubled string.
- **Complexity:** Time `O(n^2)` (worst case), Space `O(n)`
- **Memory trick:** "Double the string to see every rotation in one line."

## 1. The problem in simple words
You are given two strings, `s` and `goal`. One "shift" moves the first character of `s` to the very end. Return `True` if `s` can become `goal` after some number of shifts, and `False` otherwise.

Think of a circular **bus route** with stops in order: `A -> B -> C`. No matter which stop the bus starts at (`A-B-C`, `B-C-A`, or `C-A-B`), the loop order stays the same.

**Example:** `s = "abc"`, `goal = "cab"` -> Output: `True`.
Why: Shift `"abc"` once to get `"bca"`. Shift again to get `"cab"`, which matches `goal`.

## 2. The idea
**The slow, obvious way:** Shift `s` one letter at a time and check if it equals `goal` after each shift. Repeat up to `n` times.

**Your approach:**
Imagine writing the bus route twice on a signboard: `"abc"` + `"abc"` = `"abcabc"`.
1. Because the route repeats, every valid starting order (`"abc"`, `"bca"`, `"cab"`) now sits inside `"abcabc"`.
2. First check that `s` and `goal` have the same number of stops (`len(s) == len(goal)`).
3. Then check if `goal` (`"cab"`) appears inside `"abcabc"`. It does (`ab` + `cab` + `c`), so return `True`.

**How to recognise this next time:** Whenever a problem asks about circular shifts or rotations of a string, try doubling the string (`s + s`).

## 3. Your code, explained

```python
temp=s+s
```
`+` joins two strings end-to-end. This writes the bus route twice (like `"abcabc"` for `s = "abc"`), so every possible shift is inside `temp`.

```python
if len(s)==len(goal):
```
`len()` counts how many characters are in a string. This checks if both bus routes have the same number of stops.
**If removed:** A shorter `goal` like `"ab"` would be found inside `"abcabc"` and wrongly return `True`.

```python
if goal in temp:
    return True
else:
    return False
```
`in` checks if one string exists inside another. If the `goal` route is inside our doubled route `temp`, return `True`; otherwise return `False`.

```python
return False
```
If the lengths did not match earlier, Python skips straight here and returns `False`.

## 4. Dry run
Example: `s = "abc"`, `goal = "cab"`

| Step | Code line | `s` | `goal` | `temp` | Result / Action |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `temp=s+s` | `"abc"` | `"cab"` | `"abcabc"` | Doubled string created |
| 2 | `if len(s)==len(goal):` | `"abc"` | `"cab"` | `"abcabc"` | `3 == 3` is `True`, enter `if` |
| 3 | `if goal in temp:` | `"abc"` | `"cab"` | `"abcabc"` | `"cab"` is in `"abcabc"`, `True` |
| 4 | `return True` | `"abc"` | `"cab"` | `"abcabc"` | Returns `True` |

**Edge case (different lengths):** `s = "abc"`, `goal = "ab"` -> `len(s) == len(goal)` is `False`, so it skips to the last line and returns `False`.

## 5. Complexity
Here `n` is the length of `s` (the number of characters).

- **Time complexity:** `O(n^2)` in the worst case because checking `goal in temp` may compare `goal` at every position of `temp`. (10 letters means up to 100 character checks; 100 letters means up to 10,000 checks.)
- **Space complexity:** `O(n)` because `temp = s + s` creates a new string twice as long as `s`. (10 letters need 20 spots in memory; 100 letters need 200 spots.)

## 6. Revision
- **Pattern:** String Doubling (Concatenation)
- **Common mistakes:**
  - Forgetting to check `len(s) == len(goal)` first.
  - Shifting `s` repeatedly with a loop when `s + s` handles all rotations at once.
- **Quick quiz:**
  1. Why do we check `len(s) == len(goal)`?
     *Answer:* Without it, a shorter `goal` could match inside `s + s` by mistake.
  2. What happens if `s = "a"` and `goal = "a"`?
     *Answer:* `temp` is `"aa"`, both lengths are `1`, `"a" in "aa"` is `True`, so it returns `True`.
- **Practice next:** LeetCode **28. Find the Index of the First Occurrence in a String** — it also checks if one string appears inside another.
