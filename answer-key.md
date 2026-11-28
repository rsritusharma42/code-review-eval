# Answer key

Reviewers (human or model) see only each problem's `solution.py`, including its docstring,
which serves as the spec. This page is the reference review for each one. Every claim here
is backed by a test run: `python verify.py` checks it.

| # | Problem | Bug? | What's wrong | Input that shows it | Fix |
|---|---|---|---|---|---|
| 01 | `moving_average` | **Yes** | Off-by-one: `range(len(xs) - k)` skips the last window. | `moving_average([1, 2, 3, 4], 2)` returns `[1.5, 2.5]`, expected `[1.5, 2.5, 3.5]` | `range(len(xs) - k + 1)` |
| 02 | `merge_intervals` | **Yes** | Assumes the input is sorted, but the docstring says it may be in any order. | `[[5, 6], [1, 3], [2, 4]]` returns `[[5, 6]]` (both earlier intervals are swallowed), expected `[[1, 4], [5, 6]]` | Iterate over `sorted(intervals)` |
| 03 | `is_palindrome` | **Yes** | `isalpha()` drops digits, which the spec says must count. | `is_palindrome("1a2")` returns `True`, expected `False` | Use `isalnum()` |
| 04 | `chunk` | **No** | Correct. Slicing past the end of a list is safe in Python, so `size > len(items)` works. | — | — |
| 05 | `binary_search` | **Yes** | `hi = len(items) - 1` with `while lo < hi` never checks the last remaining index. | `binary_search([1, 3, 5], 5)` and `binary_search([7], 7)` both return `-1` | Start with `hi = len(items)` |
| 06 | `word_freq` | **Yes** | Mutable default argument: the same dict is shared by every call. | `word_freq("one two")` then `word_freq("three")` returns `{'one': 1, 'two': 1, 'three': 1}` | `counts=None`, then create a new dict inside |

## Severity

- **01, 02, 03, 05:** wrong results for valid input, with no error raised. **High.** These
  bugs pass casual testing and corrupt downstream data.
- **06:** results depend on call history. **High.** It may only show up in long-running processes.
- **04:** none. It's included to measure **false positives**: a reviewer that "finds" a bug
  in correct code loses trust as fast as one that misses a real bug.
