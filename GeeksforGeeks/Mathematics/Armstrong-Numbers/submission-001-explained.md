# Armstrong Numbers

- Platform: GeeksforGeeks
- Difficulty: Easy
- Topics: Mathematics
- Language: python3
- Result: 0.03 s
- Problem: https://www.geeksforgeeks.org/problems/armstrong-numbers2727/1
- Code: [submission-001.py](submission-001.py)

---

## Quick summary
- **Pattern:** Digit Extraction (Math)
- **Core idea:** Count how many digits the number has, then pull off each digit from right to left using math. Raise each digit to that count, add them up, and check if the sum matches the original number.
- **Complexity:** Time `O(log n)` (or `O(d)`), Space `O(log n)` (or `O(d)`), where `d` is the number of digits.
- **Memory trick:** "Mod 10 grabs the last digit; floor-divide 10 drops it."

## 1. The problem in simple words
We are given a positive whole number `n`. We need to return `True` if it is an Armstrong number, or `False` if it is not. An Armstrong number is a number where raising each digit to the total digit count and adding them gives back `n`.

**Real-life analogy:** Imagine a cricket scoreboard showing `153` runs. To check if it is a "magic score", count how many digits are on the board (3 digits). Raise each digit to the power of 3 and add them up in a counter. If the counter matches the scoreboard, it is magic!

**Example:** Input `n = 153` gives `True`. Why? `153` has 3 digits, and `1^3 + 5^3 + 3^3 = 1 + 125 + 27 = 153`, which equals the original number.

## 2. The idea
**The slow, obvious way:** Turn `n` into text, loop over every character, turn each character back into an integer, raise it to the digit count, and sum them up.

**Your approach (with `n = 153`):**
1. Copy `153` onto a scratchpad (`num`) and count its digits (`3`).
2. Pull the rightmost digit (`3`), add `3^3 = 27` to a counter, and erase `3` from the scratchpad (`15`).
3. Repeat with `5` (`5^3 = 125`, counter becomes `152`, scratchpad `1`) and `1` (`1^3 = 1`, counter becomes `153`, scratchpad `0`).
4. Check if the counter (`153`) equals the scoreboard (`153`).

**How to recognise this next time:** When a problem asks about the digits of a number (like reversing a number or summing its digits), think "mod 10 and divide by 10".

## 3. Your code, explained
```python3
num=n
```
Copies `n` into `num`, like writing the cricket score on a scratchpad. **If removed:** We would destroy `n` inside the loop, and `total == n` would fail at the end.

```python3
lod=len(str(n))
```
`str()` turns a number into text, and `len()` counts its characters. This counts the digits on the scoreboard (`len(str(153))` is `3`).

```python3
total=0
```
Starts our sum counter at `0`.

```python3
while num>0:
```
Keeps repeating as long as digits are left on the scratchpad.

```python3
    last=num%10
```
`%` (modulo) gives the remainder after dividing by 10, which is always the rightmost digit (`153 % 10` gives `3`).

```python3
    total=total+(last**lod)
```
`**` means "raised to the power of". Adds `3 ** 3` (`27`) to our counter `total`.

```python3
    num=num//10
```
`//` (floor division) divides by 10 and drops the remainder, erasing the rightmost digit (`153 // 10` becomes `15`). **If removed:** `num` stays `153` forever, causing an infinite loop.

```python3
if total==n:
    return True
else:
    return False
```
Checks if our counter matches the original cricket scoreboard and returns `True` or `False`.

## 4. Dry run
Trace for `n = 153` (so `lod = 3`):

| Step | `num` (start of loop) | `last` | `total` | `num` (end of loop) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `153` | `3` | `0 + 27 = 27` | `15` |
| 2 | `15` | `5` | `27 + 125 = 152` | `1` |
| 3 | `1` | `1` | `152 + 1 = 153` | `0` |

Loop stops because `num` is `0`. Since `total == n` (`153 == 153`), it returns `True`.

**Edge case:** For a single-digit input like `n = 5`, `lod` is `1`, `total` becomes `5 ** 1 = 5`, and it returns `True`.

## 5. Complexity
Here `n` is the input number, and `d` is how many digits `n` has (`d` is about `log10(n)`).

- **Time complexity:** `O(d)` (which is `O(log n)`). The loop runs once per digit: a 3-digit number (`153`) takes 3 steps, and a 6-digit number (`100000`) takes 6 steps.
- **Space complexity:** `O(d)` (which is `O(log n)`). `str(n)` creates a short string holding all `d` digits: 3 digits take 3 characters of memory, 6 digits take 6 characters.

## 6. Revision
- **Pattern:** Digit Extraction (Modulo and Floor Division)
- **Common mistakes:**
  - Changing `n` directly in the loop and losing the original number for the final check.
  - Using `/` instead of `//`, which creates decimals like `15.3` instead of `15`.
- **Quick quiz:**
  1. What does `482 % 10` return? **Answer:** `2` (the last digit).
  2. What does `482 // 10` return? **Answer:** `48` (the number without its last digit).
- **Practice next:** LeetCode 9 (Palindrome Number) — it uses the exact same `num = n`, `% 10`, and `// 10` trick to read digits from right to left.
