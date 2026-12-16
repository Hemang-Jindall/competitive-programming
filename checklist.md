# Pre-submit checklist

Run this before every submission (about 30 seconds). Add a line whenever a bug repeats in `log.md`.

1. **Input:** does every line I read match the format? `.split()` present? Test-case (`t`) loop present?
2. **In-place methods return `None`:** `sort()`, `reverse()`, `append()`. Never assign their result (`s = s.sort()`).
3. **Bounds:** `range()` end, 0- versus 1-indexing. Mentally run n = 1 and n = 2.
4. **Right variable:** am I printing the running best (`max_count`) or the last loop value (`total`)?
5. **Operators:** `==` compares, `=` assigns (`a, b = b, a`, not `a, b == b, a`). Compare like with like (`len(word) > 10`, not `word > 10`).
6. **Parentheses:** the whole expression goes inside `min(...)` / `max(...)`, not just the first argument.
7. **Edge cases:** n = 1, all equal, already sorted, reverse sorted, maximum values.
8. **Complexity:** worst-case operations versus the time limit, at Python speed (CPython about 10^7 simple operations per second).
9. **Output:** one line per test, correct separators (`print(*a)` for a spaced list).
10. **Interpreter:** submit loop-heavy pure-Python code as PyPy, not CPython.
