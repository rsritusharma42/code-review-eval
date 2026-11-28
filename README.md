# code-review-eval

A small evaluation set for **software engineering evaluation**: can a reviewer, human or AI,
find the real bug in model-written code without inventing bugs that aren't there?

It contains six short Python functions, presented as model-written solutions. Five contain a
realistic bug that runs without error but gives wrong results. One is correct, to measure
false positives. Hidden tests, an answer key, a grading rubric and graded example reviews are
included.

---

## What's inside

```
problems/NN-name/
    solution.py         the code under review; its docstring is the spec
    test_solution.py    hidden tests that expose the bug
    fixed.py            the reference fix (absent when there is no bug)
answer-key.md           the bug, a failing input and the fix for each problem
rubric.md               how to score a review: detection, accuracy, evidence, fix
graded-reviews.md       example reviews scored from 1 to 5, with grader's notes
verify.py               proves the answer key against real test runs
```

| # | Function | Bug type |
|---|---|---|
| 01 | `moving_average` | Off-by-one in a range |
| 02 | `merge_intervals` | Unstated assumption (sorted input) |
| 03 | `is_palindrome` | Spec mismatch (`isalpha` vs `isalnum`) |
| 04 | `chunk` | **None**: false-positive check |
| 05 | `binary_search` | Boundary condition |
| 06 | `word_freq` | Mutable default argument |

These are the kinds of bugs that slip through review: each looks plausible, passes a casual
test, and fails silently.

## Verified, not asserted

An answer key is only useful if it's right. `verify.py` runs the hidden tests against each
solution and each fix:

```
$ python verify.py
OK   01-moving-average      solution fails, fixed passes
OK   02-merge-intervals     solution fails, fixed passes
OK   03-palindrome          solution fails, fixed passes
OK   04-chunk               no bug: solution passes
OK   05-binary-search       solution fails, fixed passes
OK   06-word-freq           solution fails, fixed passes
All problems match the answer key.
```

Requires only Python 3.10+.

## Using it to evaluate an AI reviewer

1. Give the reviewer each `solution.py` with the prompt: *"Review this function against its
   docstring. Report any bug with an input that demonstrates it, or say there are none."*
2. Score each review with [rubric.md](rubric.md) against [answer-key.md](answer-key.md).
3. Report detection rate and false-positive rate separately. A reviewer that flags
   everything can have perfect detection and still be useless.

## License

MIT. See [LICENSE](LICENSE).
